$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
Set-Location -LiteralPath $Root
$PyExe = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe"
if (-not (Test-Path -LiteralPath $PyExe)) { $PyExe = "python" }
& $PyExe (Join-Path $Root "scripts\launch.py") @args
