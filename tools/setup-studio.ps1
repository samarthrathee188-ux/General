# One command that puts everything the films need on a Windows laptop. Run from the repository folder in PowerShell:
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
#   .\tools\setup-studio.ps1
# Safe to run again. Written on Linux and NOT yet run on Windows: if a step fails, send back the red text.
$ErrorActionPreference = "Stop"; $ProgressPreference = "SilentlyContinue"
if (Test-Path variable:PSNativeCommandUseErrorActionPreference) { $PSNativeCommandUseErrorActionPreference = $false }
$Repo = Split-Path $PSScriptRoot -Parent; $Work = if ($env:VARNISH_HOME) { $env:VARNISH_HOME } else { Join-Path $HOME "varnish" }; $Voices = Join-Path $Work "voices"
New-Item -ItemType Directory -Force -Path $Voices, (Join-Path $Work "videos") | Out-Null
function Has($c) { $null -ne (Get-Command $c -ErrorAction SilentlyContinue) }
function Check($what) { if ($LASTEXITCODE -ne 0) { throw "$what failed with exit code $LASTEXITCODE" } }

Write-Host "`n== Programs" -ForegroundColor Cyan; $new = $false
foreach ($p in @(@("ffmpeg", "Gyan.FFmpeg"), @("node", "OpenJS.NodeJS.LTS"), @("python", "Python.Python.3.13"), @("git", "Git.Git"))) {
    if (Has $p[0]) { Write-Host "ok  $($p[0])"; continue }
    if (-not (Has winget)) { throw "$($p[0]) is missing and winget is not available. Install $($p[0]) by hand, then run this again." }
    winget install --id $p[1] -e --accept-package-agreements --accept-source-agreements; $new = $true
}
if ($new) { Write-Host "`nPrograms were just installed. Close this window, open a NEW PowerShell, and run this script again." -ForegroundColor Yellow; exit 0 }

Write-Host "`n== Python tools" -ForegroundColor Cyan
$Py = Join-Path $Work ".venv\Scripts\python.exe"
if (-not (Test-Path $Py)) { python -m venv (Join-Path $Work ".venv"); Check "making the Python environment" }
& $Py -m pip install -q --disable-pip-version-check -r (Join-Path $PSScriptRoot "requirements-studio.txt"); Check "installing the Python tools"
& $Py -c "import kokoro_onnx,onnx,soundfile,numpy,PIL;print('ok  kokoro, soundfile, numpy, pillow')"; Check "loading the Python tools"

Write-Host "`n== 3D engine" -ForegroundColor Cyan
Push-Location (Join-Path $Repo "studio\scene3d")
try { npm.cmd install --silent --no-audit --no-fund --no-package-lock; Check "npm install"; npx.cmd playwright install chromium; Check "installing the browser that draws the films" } finally { Pop-Location }

Write-Host "`n== Narrator (Kokoro-82M, Apache-2.0)" -ForegroundColor Cyan
$Base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
$Files = [ordered]@{ "voices-v1.0.bin" = "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"; "kokoro-v1.0.onnx" = "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5" }
foreach ($f in $Files.Keys) {
    $to = Join-Path $Voices $f
    if (-not ((Test-Path $to) -and ((Get-FileHash $to -Algorithm SHA256).Hash -eq $Files[$f]))) {
        Write-Host "downloading $f"; Invoke-WebRequest "$Base/$f" -OutFile $to -UseBasicParsing
        if ((Get-FileHash $to -Algorithm SHA256).Hash -ne $Files[$f]) { throw "$f did not download correctly. Run this again." }
    }
    Write-Host "ok  $f"
}
Write-Host "`nReady." -ForegroundColor Green
Write-Host "python   $Py"; Write-Host "voices   $Voices"
Write-Host "The .sh scripts run in Git Bash, which came with Git."
