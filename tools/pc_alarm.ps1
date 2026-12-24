# pc_alarm.ps1 -Server root@<shared server> : owner 2026-12-24 ("play some sort of 3-minute music sound on my computer so I know
# to come back and check it"). Run every 2 minutes by a Windows scheduled task on the owner's PC (see PLAYBOOK, NEEDS PICK).
# Reads the shared server's logs/alerts.log over SSH; on a NEW "NEEDS PICK" line it plays a sound for 3 minutes and shows
# the alert. Remembers the last line it saw in %USERPROFILE%\ugc-alarm\seen.txt. No server address is kept in this file.
param([Parameter(Mandatory = $true)][string]$Server, [int]$Seconds = 180, [string]$Match = "NEEDS PICK")
$dir = Join-Path $env:USERPROFILE "ugc-alarm"; New-Item -ItemType Directory -Force $dir | Out-Null
$seenF = Join-Path $dir "seen.txt"; $seen = if (Test-Path $seenF) { [int](Get-Content $seenF -Raw) } else { -1 }
$lines = @(& ssh -o BatchMode=yes -o ConnectTimeout=20 $Server "cat /root/ugc-video-kit/logs/alerts.log" 2>$null)
if ($LASTEXITCODE -ne 0 -or $lines.Count -eq 0) { exit 0 }
if ($seen -lt 0 -or $seen -gt $lines.Count) { Set-Content $seenF $lines.Count; exit 0 }   # first run: start from now
$new = @($lines | Select-Object -Skip $seen | Where-Object { $_ -match $Match })
Set-Content $seenF $lines.Count
if ($new.Count -eq 0) { exit 0 }
Add-Content (Join-Path $dir "alarm.log") ((Get-Date -Format "MM-dd HH:mm ") + ($new -join " / "))
$wav = "$env:WINDIR\Media\Alarm01.wav"; if (-not (Test-Path $wav)) { $wav = "$env:WINDIR\Media\Windows Notify System Generic.wav" }
$p = New-Object System.Media.SoundPlayer $wav
$msgF = Join-Path $dir "last_alert.txt"; Set-Content $msgF ($new -join "`r`n")
Start-Process -WindowStyle Normal notepad.exe -ArgumentList "`"$msgF`"" | Out-Null
$p.PlayLooping(); Start-Sleep -Seconds $Seconds; $p.Stop()
