<?php
/*
 * Bau-Haus Cerveteri · disponibilità dal calendario Google
 * Legge l'indirizzo segreto iCal da config.php (che esiste solo sul server)
 * e restituisce in JSON solo le date occupate, senza titoli né altri dati.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

$cacheDir  = __DIR__ . '/cache';
$cacheFile = $cacheDir . '/disponibilita.json';
$cacheTtl  = 900; // 15 minuti

function rispondi(int $status, array $dati): void {
    http_response_code($status);
    header('Cache-Control: ' . ($status === 200 ? 'public, max-age=300' : 'no-store'));
    echo json_encode($dati, JSON_UNESCAPED_SLASHES);
    exit;
}

// 1. Cache ancora valida: la restituisco subito
if (is_file($cacheFile) && time() - filemtime($cacheFile) < $cacheTtl) {
    rispondi(200, json_decode((string) file_get_contents($cacheFile), true) ?: ['busy' => []]);
}

// 2. Configurazione
$config = is_file(__DIR__ . '/config.php') ? require __DIR__ . '/config.php' : null;
$url = is_array($config) ? trim((string) ($config['ical_url'] ?? '')) : '';
if ($url === '' || strpos($url, 'https://calendar.google.com/') !== 0) {
    rispondi(503, ['error' => 'calendario non configurato']);
}

// 3. Scarico il calendario
$ics = false;
if (function_exists('curl_init')) {
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_FOLLOWLOCATION => true,
        CURLOPT_TIMEOUT        => 10,
        CURLOPT_USERAGENT      => 'BauHausCerveteri/1.0',
    ]);
    $ics = curl_exec($ch);
    if (curl_getinfo($ch, CURLINFO_HTTP_CODE) !== 200) { $ics = false; }
    curl_close($ch);
} else {
    $ics = @file_get_contents($url, false, stream_context_create(['http' => ['timeout' => 10]]));
}

if ($ics === false || strpos((string) $ics, 'BEGIN:VCALENDAR') === false) {
    // Google non risponde: meglio una cache vecchia che niente
    if (is_file($cacheFile)) {
        rispondi(200, json_decode((string) file_get_contents($cacheFile), true) ?: ['busy' => []]);
    }
    rispondi(502, ['error' => 'calendario non raggiungibile']);
}

// 4. Leggo gli eventi
$tz    = new DateTimeZone('Europe/Rome');
$oggi  = new DateTimeImmutable('today', $tz);
$fine  = $oggi->modify('+14 months');
$busy  = [];

$ics   = preg_replace("/\r?\n[ \t]/", '', str_replace("\r\n", "\n", (string) $ics)); // righe spezzate
$righe = explode("\n", $ics);

function leggiData(string $riga, DateTimeZone $tz): ?array {
    // Restituisce [data, tuttoIlGiorno]
    if (!preg_match('/^[A-Z]+((?:;[^:]*)?):(\d{8})(T(\d{6})(Z?))?/', $riga, $m)) { return null; }
    $parametri = $m[1];
    if (empty($m[3])) {
        $d = DateTimeImmutable::createFromFormat('!Ymd', $m[2], $tz);
        return $d ? [$d, true] : null;
    }
    $zona = $tz;
    if ($m[5] === 'Z') {
        $zona = new DateTimeZone('UTC');
    } elseif (preg_match('/TZID=([^;:]+)/', $parametri, $t)) {
        try { $zona = new DateTimeZone($t[1]); } catch (Exception $e) { $zona = $tz; }
    }
    $d = DateTimeImmutable::createFromFormat('YmdHis', $m[2] . $m[4], $zona);
    return $d ? [$d->setTimezone($tz), false] : null;
}

$inizio = null; $termine = null; $annullato = false; $dentro = false;
foreach ($righe as $riga) {
    if ($riga === 'BEGIN:VEVENT') { $dentro = true; $inizio = $termine = null; $annullato = false; continue; }
    if (!$dentro) { continue; }
    if (strpos($riga, 'DTSTART') === 0) { $inizio = leggiData($riga, $tz); continue; }
    if (strpos($riga, 'DTEND') === 0)   { $termine = leggiData($riga, $tz); continue; }
    if (strpos($riga, 'STATUS:CANCELLED') === 0) { $annullato = true; continue; }
    if ($riga !== 'END:VEVENT') { continue; }
    $dentro = false;
    if ($annullato || $inizio === null) { continue; }

    [$da, $giornoIntero] = $inizio;
    $da = $da->setTime(0, 0);
    if ($termine === null) {
        $a = $da->modify('+1 day');                         // evento di un solo giorno
    } else {
        [$a, $fineGiornoIntero] = $termine;
        if ($fineGiornoIntero) {
            $a = $a->setTime(0, 0);                         // DTEND giornaliero è già escluso
        } else {
            $a = $a->format('His') === '000000' ? $a->setTime(0, 0) : $a->setTime(0, 0)->modify('+1 day');
        }
        if ($a <= $da) { $a = $da->modify('+1 day'); }
    }
    if ($a <= $oggi || $da >= $fine) { continue; }
    if ($da < $oggi) { $da = $oggi; }
    if ($a > $fine)  { $a = $fine; }
    for ($g = $da; $g < $a; $g = $g->modify('+1 day')) {
        $busy[$g->format('Y-m-d')] = true;
    }
}

$busy = array_keys($busy);
sort($busy);
$dati = ['updated' => (new DateTimeImmutable('now', $tz))->format(DATE_ATOM), 'busy' => $busy];

// 5. Salvo la cache e rispondo
if (!is_dir($cacheDir)) { @mkdir($cacheDir, 0755, true); }
@file_put_contents($cacheFile, json_encode($dati, JSON_UNESCAPED_SLASHES), LOCK_EX);
rispondi(200, $dati);
