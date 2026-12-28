# topaz_worker.ps1 : runs ON the Shadow PC (owner 2026-12-28). Takes approved videos from the kit server, runs Topaz, sends them back.
#   Set up once:   topaz_worker.ps1 -Setup -Server root@<server> -HostKey "ssh-ed25519 AAAA..."
#   Then it starts by itself at every sign-in (Startup folder) in a small window called "Topaz worker".
# It connects out to the server with its own key, which can only fetch and return queued videos (tools/topaz.py gate).
# Topaz Video AI 6.x must be installed and signed in. Do not update to "Topaz Video": the command-line tool may be gone there.
# No server address or key is kept in this file (public repo).
param([switch]$Setup, [string]$Server, [string]$HostKey, [string]$Ffmpeg, [string]$Dir = "$env:USERPROFILE\topaz-worker",
      [string]$Key, [string]$Gate = "", [switch]$Once)
$ErrorActionPreference = "Stop"
$cfgF = Join-Path $Dir "config.json"; $known = Join-Path $Dir "known_hosts"; $work = Join-Path $Dir "work"
New-Item -ItemType Directory -Force $work | Out-Null

function Write-Line([string]$t) { $l = (Get-Date -Format "MM-dd HH:mm:ss ") + $t; Write-Host $l; Add-Content (Join-Path $Dir "worker.log") $l }

# cmd does the < and > so video bytes are never touched by PowerShell. Returns the exit code.
function Invoke-Gate([string]$Words, [string]$In = "NUL", [string]$Out = "NUL") {
    $c = "ssh -i `"$($cfg.Key)`" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 -o StrictHostKeyChecking=yes " +
         "-o `"UserKnownHostsFile=\`"$($known -replace '\\', '/')\`"`" $($cfg.Server) `"$($cfg.Gate)$Words`" < `"$In`" > `"$Out`" 2> `"$work\ssh.err`""
    $p = Start-Process cmd.exe -ArgumentList "/d /s /c `"$c`"" -NoNewWindow -PassThru; $null = $p.Handle; $p.WaitForExit(); return $p.ExitCode
}

function Find-Ffmpeg {
    foreach ($r in "$env:ProgramFiles\Topaz Labs LLC", "${env:ProgramFiles(x86)}\Topaz Labs LLC") {
        if (Test-Path $r) { $f = Get-ChildItem $r -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1; if ($f) { return $f.FullName } }
    }
}

function Set-Models {   # Topaz's ffmpeg finds its models through these two
    $m = "$env:ProgramData\Topaz Labs LLC\Topaz Video AI\models"
    foreach ($n in "TVAI_MODEL_DIR", "TVAI_MODEL_DATA_DIR") {
        $have = [Environment]::GetEnvironmentVariable($n); if (-not $have) { $have = [Environment]::GetEnvironmentVariable($n, "Machine") }
        if (-not $have -and (Test-Path $m)) { $have = $m }
        if ($have) { [Environment]::SetEnvironmentVariable($n, $have) }
    }
}

# Runs Topaz's ffmpeg from its own folder. $Id: tell the server every minute that the video is still being worked on.
function Invoke-Topaz([string]$Arguments, [string]$Log, [string]$Id) {
    $c = "`"$($cfg.Ffmpeg)`" -y -hide_banner -nostdin $Arguments > `"$Log`" 2>&1"
    $p = Start-Process cmd.exe -ArgumentList "/d /s /c `"$c`"" -WorkingDirectory (Split-Path $cfg.Ffmpeg) -NoNewWindow -PassThru
    $null = $p.Handle; $n = 0
    while (-not $p.WaitForExit(5000)) { $n++; if ($Id -and $n % 12 -eq 0) { $null = Invoke-Gate "beat $Id" } }
    return $p.ExitCode
}

if ($Setup) {
    if (-not $Server) { throw "-Server is missing" }
    if (-not $Ffmpeg) { $Ffmpeg = Find-Ffmpeg }
    if (-not $Ffmpeg) { throw "Topaz's ffmpeg.exe was not found. Is Topaz Video AI installed on this PC?" }
    if (-not $Key) { $Key = Join-Path $Dir "id_topaz"; if (-not (Test-Path $Key)) { cmd /d /c "ssh-keygen -q -t ed25519 -N `"`" -C shadow-topaz -f `"$Key`"" } }
    if ($HostKey) { [IO.File]::WriteAllText($known, "$($Server.Split('@')[-1]) $HostKey`n") }
    [pscustomobject]@{ Server = $Server; Ffmpeg = $Ffmpeg; Key = $Key; Gate = $Gate } | ConvertTo-Json | Set-Content $cfgF -Encoding utf8
    $me = Join-Path $Dir "topaz_worker.ps1"; if ($PSCommandPath -ne $me) { Copy-Item $PSCommandPath $me -Force }
    if (-not $Once) {
        $start = Join-Path ([Environment]::GetFolderPath("Startup")) "Topaz worker.cmd"
        "@start `"Topaz worker`" /min powershell -NoProfile -ExecutionPolicy Bypass -File `"$me`" -Dir `"$Dir`"" | Set-Content $start -Encoding ascii
        Start-Process $start -WindowStyle Hidden
    }
    Write-Host "`nTopaz found: $Ffmpeg`n`nSend this one line to Claude (it is a PUBLIC key, safe to share):`n"
    if (Test-Path "$Key.pub") { Get-Content "$Key.pub" }
    return
}

$cfg = Get-Content $cfgF -Raw | ConvertFrom-Json
$one = New-Object Threading.Mutex($false, ("topaz-worker-" + ($Dir -replace '\W', '_'))); $mine = $false
try { $mine = $one.WaitOne(0) } catch [Threading.AbandonedMutexException] { $mine = $true }
if (-not $mine) { Write-Host "The Topaz worker is already running."; return }
$host.UI.RawUI.WindowTitle = "Topaz worker"; Set-Models
Write-Line "Started. Waiting for approved videos. Keep this window open."
$hello = $false; $down = $false
while ($true) {
    try {
        if (-not $hello) {   # once per start: what this Topaz can do goes to the server's worker.log, so problems can be read there
            $r = Join-Path $work "hello.txt"; $a = Join-Path $work "h.txt"
            "ffmpeg: $($cfg.Ffmpeg)`nTVAI_MODEL_DIR=$env:TVAI_MODEL_DIR`nTVAI_MODEL_DATA_DIR=$env:TVAI_MODEL_DATA_DIR" | Set-Content $r -Encoding utf8
            (Get-CimInstance Win32_VideoController | ForEach-Object { "GPU: $($_.Name) $($_.DriverVersion)" }) | Add-Content $r -Encoding utf8
            "-version", "-h filter=tvai_up", "-h filter=tvai_fi", "-h encoder=h264_nvenc" | ForEach-Object { $q = $_; $null = Invoke-Topaz $q $a; "### $q"; Get-Content $a -TotalCount 90 } | Add-Content $r -Encoding utf8
            if ((Invoke-Gate "log" $r) -eq 0) { $hello = $true }
        }
        $jf = Join-Path $work "next.json"
        if ((Invoke-Gate "next" "NUL" $jf) -ne 0) {
            if (-not $down) { Write-Line ("Cannot reach the server, trying again every minute: " + (Get-Content "$work\ssh.err" -Raw)) }; $down = $true
            if ($Once) { exit 1 }; Start-Sleep 60; continue
        }
        if ($down) { Write-Line "Connected to the server."; $down = $false }
        $j = Get-Content $jf -Raw | ConvertFrom-Json
        if (-not $j.id) { if ($Once) { return }; Start-Sleep 30; continue }
        $in = Join-Path $work "$($j.id)_in.mp4"; $out = Join-Path $work "$($j.id)_out.mp4"; $log = Join-Path $work "$($j.id).txt"; $t0 = Get-Date
        try {
            Write-Line "$($j.name): fetching"
            if ((Invoke-Gate "get $($j.id)" "NUL" $in) -ne 0 -or (Get-Item $in).Length -ne $j.size) { throw "download from the server was cut off" }
            Write-Line "$($j.name): Topaz is running"
            $rc = Invoke-Topaz ("-i `"$in`" -sws_flags spline+accurate_rnd+full_chroma_int -vf `"$($j.filter)`" -an -c:v h264_nvenc -preset p5 " +
                "-rc constqp -qp 16 -profile:v high -pix_fmt yuv420p `"$out`"") $log $j.id
            if ($rc -ne 0 -or -not (Test-Path $out)) { throw ("Topaz stopped with code $rc`n" + ((Get-Content $log -Tail 12) -join "`n")) }
            Write-Line "$($j.name): sending back"
            if ((Invoke-Gate "put $($j.id)" $out) -ne 0) { throw ("upload failed: " + (Get-Content "$work\ssh.err" -Raw)) }
            Write-Line ("$($j.name): done in {0:N1} min" -f ((Get-Date) - $t0).TotalMinutes)
        } catch {
            Write-Line "$($j.name): FAILED $_"; $e = Join-Path $work "why.txt"; "$_" | Set-Content $e -Encoding utf8; $null = Invoke-Gate "fail $($j.id)" $e
        }
        Remove-Item $in, $out -ErrorAction SilentlyContinue   # only this video's own temporary copies
    } catch { Write-Line "Problem: $_"; if ($Once) { exit 1 }; Start-Sleep 60 }
    if ($Once) { return }
}
