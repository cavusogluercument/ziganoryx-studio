$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$backend = Join-Path $root "backend"
$frontend = Join-Path $root "frontend"
Get-Command python, npm.cmd -ErrorAction Stop | Out-Null
$venv = Join-Path $backend ".venv"
$python = Join-Path $venv "Scripts\python.exe"
if (!(Test-Path $python)) {
    python -m venv $venv
    if ($LASTEXITCODE -ne 0) { throw "Virtual environment creation failed" }
}
& $python -m pip install -r (Join-Path $backend "requirements.txt")
if ($LASTEXITCODE -ne 0) { throw "Python dependency installation failed" }
Push-Location $frontend
try {
    npm.cmd install
    if ($LASTEXITCODE -ne 0) { throw "Frontend dependency installation failed" }
} finally { Pop-Location }
$api = $null
$ui = $null
try {
    $api = Start-Process -FilePath $python -ArgumentList "-m uvicorn main:app --host 127.0.0.1 --port 8000 --no-access-log" -WorkingDirectory $backend -PassThru -NoNewWindow
    $ui = Start-Process -FilePath "cmd.exe" -ArgumentList "/d /c npm.cmd run dev -- --host 127.0.0.1 --strictPort" -WorkingDirectory $frontend -PassThru -NoNewWindow
    $ready = $false
    for ($i=0; $i -lt 60; $i++) {
        if ($api.HasExited -or $ui.HasExited) { throw "Studio process exited unexpectedly" }
        try {
            $health = Invoke-RestMethod "http://127.0.0.1:8000/health" -TimeoutSec 2
            $page = Invoke-WebRequest "http://127.0.0.1:5173/" -UseBasicParsing -TimeoutSec 2
            if ($health.status -eq "ok" -and $page.StatusCode -eq 200) { $ready = $true; break }
        } catch {}
        Start-Sleep -Seconds 1
    }
    if (!$ready) { throw "Studio startup timed out" }
    Start-Process "http://127.0.0.1:5173/"
    Read-Host "Studio is running. Press Enter to stop"
} finally {
    foreach ($process in @($ui,$api)) {
        if ($null -ne $process -and !$process.HasExited) {
            taskkill.exe /PID $process.Id /T /F | Out-Null
        }
    }
}
