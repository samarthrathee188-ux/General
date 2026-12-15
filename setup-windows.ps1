# Varnish - one-shot laptop setup for Windows.
#
# Run from the repo root in PowerShell:
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
#   .\setup-windows.ps1
#
# It installs ffmpeg if missing, builds the Python environment, downloads the
# narration voice, creates the working folders, runs the test suites and
# generates a voice sample for you to listen to.
#
# NOTE: this script was written on Linux and has NOT been run on Windows.
# If a step fails, the error is printed with the command that caused it;
# send that back rather than guessing.

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$Repo    = $PSScriptRoot
$Work    = Join-Path $HOME "varnish"
$Voice   = Join-Path $Work "voices"
$Failed  = @()

function Step($n, $text) { Write-Host "`n[$n] $text" -ForegroundColor Cyan }
function Ok($text)       { Write-Host "    OK  $text" -ForegroundColor Green }
function Warn($text)     { Write-Host "    !   $text" -ForegroundColor Yellow }
function Bad($text)      { Write-Host "    X   $text" -ForegroundColor Red; $script:Failed += $text }
function Has($cmd)       { $null -ne (Get-Command $cmd -ErrorAction SilentlyContinue) }

Write-Host "Varnish setup" -ForegroundColor White
Write-Host "repo:    $Repo"
Write-Host "working: $Work"

# ---------------------------------------------------------------- 1. ffmpeg
Step 1 "ffmpeg"
if (Has ffmpeg) {
    Ok ((ffmpeg -version 2>&1 | Select-Object -First 1) -replace '\s+$', '')
} elseif (Has winget) {
    Warn "not found - installing via winget (accept any prompt)"
    winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
    Warn "ffmpeg was just installed: close this window, open a NEW PowerShell, and run this script again so PATH picks it up."
    exit 0
} else {
    Bad "ffmpeg missing and winget unavailable. Install ffmpeg manually, then re-run."
}

# libass decides whether burned captions work at all, and it fails silently.
if (Has ffmpeg) {
    $cfg = (ffmpeg -version 2>&1) -join " "
    if ($cfg -match "enable-libass") { Ok "libass present - burned captions will render" }
    else { Bad "this ffmpeg has NO libass. Captions will silently fail with no error. Install a full build (winget install Gyan.FFmpeg)." }
}

# ---------------------------------------------------------------- 2. Python
Step 2 "Python"
$py = $null
foreach ($c in @("python", "python3", "py")) {
    if (Has $c) {
        $v = (& $c --version 2>&1) -join ""
        if ($v -match "Python 3\.(\d+)" -and [int]$Matches[1] -ge 10) { $py = $c; Ok "$v  ($c)"; break }
    }
}
if (-not $py) { Bad "Python 3.10+ not found. Install from python.org and tick 'Add python.exe to PATH'." }

# ------------------------------------------------------- 3. virtual environment
$pip = $null
if ($py) {
    Step 3 "Python environment"
    $venv = Join-Path $Repo "clipkit\.venv"
    if (-not (Test-Path $venv)) { & $py -m venv $venv }
    $pip    = Join-Path $venv "Scripts\pip.exe"
    $vpy    = Join-Path $venv "Scripts\python.exe"
    if (-not (Test-Path $pip)) { Bad "venv created but pip.exe missing at $pip" }
    else {
        & $pip install --quiet --upgrade pip
        & $pip install --quiet -r (Join-Path $Repo "clipkit\requirements.txt")
        & $pip install --quiet piper-tts pillow
        Ok "dependencies installed into clipkit\.venv"
        Ok "av pinned below 16 - faster-whisper crashes on PyAV 16+"
    }
}

# ------------------------------------------------------------- 4. working tree
Step 4 "Working folders"
foreach ($d in @($Work, $Voice, (Join-Path $Work "videos"), (Join-Path $Work "assets"))) {
    if (-not (Test-Path $d)) { New-Item -ItemType Directory -Path $d -Force | Out-Null }
}
Ok "$Work  (videos, assets, voices)"

# ---------------------------------------------------------------- 5. the voice
if ($pip -and (Test-Path $pip)) {
    Step 5 "Narration voice"
    $onnx = Join-Path $Voice "en_US-lessac-medium.onnx"
    if (Test-Path $onnx) { Ok "already downloaded" }
    else {
        Push-Location $Voice
        try {
            & (Join-Path $Repo "clipkit\.venv\Scripts\python.exe") -m piper.download_voices en_US-lessac-medium
            if (Test-Path $onnx) { Ok "en_US-lessac-medium (~63 MB)" } else { Bad "voice download produced no .onnx file" }
        } catch { Bad "voice download failed: $_" } finally { Pop-Location }
    }
}

# ----------------------------------------------------------------- 6. the tests
if ($pip -and (Test-Path $pip)) {
    Step 6 "Test suites"
    $vpy = Join-Path $Repo "clipkit\.venv\Scripts\python.exe"
    foreach ($suite in @("clipkit\tests", "studio\tests", "ytscout\tests")) {
        $path = Join-Path $Repo $suite
        if (-not (Test-Path $path)) { Warn "$suite not found"; continue }
        $out = & $vpy -m pytest $path -q 2>&1 | Select-Object -Last 2
        if ($LASTEXITCODE -eq 0) { Ok "$suite  $($out -join ' ')" } else { Bad "$suite failed: $($out -join ' ')" }
    }
}

# ------------------------------------------------------------- 7. voice sample
if ($pip -and (Test-Path (Join-Path $Voice "en_US-lessac-medium.onnx"))) {
    Step 7 "Voice sample"
    $sample = Join-Path $Work "voice-test.wav"
    $line = "The first diamond you ever bought was priced by a company that also decided how many diamonds the world would see that year. This is how that worked, and why it stopped."
    $piper = Join-Path $Repo "clipkit\.venv\Scripts\piper.exe"
    if (Test-Path $piper) {
        $line | & $piper -m (Join-Path $Voice "en_US-lessac-medium.onnx") -f $sample
        if (Test-Path $sample) { Ok "wrote $sample" } else { Bad "piper produced no file" }
    } else { Bad "piper.exe not found at $piper" }
}

# -------------------------------------------------------------------- summary
Write-Host "`n--------------------------------------------------" -ForegroundColor White
if ($Failed.Count -eq 0) {
    Write-Host "Setup complete." -ForegroundColor Green
    Write-Host ""
    Write-Host "Next, in order:"
    Write-Host "  1. Play $Work\voice-test.wav on headphones."
    Write-Host "     Decide whether that voice carries 12 minutes. If not, budget"
    Write-Host "     ElevenLabs Creator at about 22 a month."
    Write-Host "  2. Tick 'Decide where project files live' on the checklist - it is $Work."
    Write-Host "  3. Start phase 5: research for video one."
} else {
    Write-Host "Setup finished with $($Failed.Count) problem(s):" -ForegroundColor Red
    $Failed | ForEach-Object { Write-Host "  - $_" -ForegroundColor Red }
    Write-Host "`nSend these back rather than working around them." -ForegroundColor Yellow
}
