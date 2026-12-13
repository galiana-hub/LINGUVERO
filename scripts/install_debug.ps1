param(
    [string]$Apk = "dist\LINGUVERO-0.1.0-preview-debug.apk"
)

$ErrorActionPreference = "Stop"

$adb = Join-Path $env:LOCALAPPDATA "Android\Sdk\platform-tools\adb.exe"
if (-not (Test-Path $adb)) {
    $adb = "adb"
}

if (-not (Test-Path $Apk)) {
    throw "No se encontró el APK: $Apk"
}

$apkPath = (Resolve-Path $Apk).Path
Write-Host "Usando ADB: $adb"
Write-Host "APK: $apkPath"

$connected = & $adb devices | Select-String "device$"
if (-not $connected) {
    Write-Host "No hay ningún teléfono conectado y autorizado." -ForegroundColor Yellow
    Write-Host "Activa Depuración USB en el teléfono y acepta el aviso de la pantalla."
    exit 1
}

& $adb install -r $apkPath
if ($LASTEXITCODE -ne 0) {
    throw "La instalación falló. Si ya existe otra versión con otra firma, desinstala primero: adb uninstall com.linguvero.app.debug"
}

& $adb shell am start -n "com.linguvero.app.debug/com.linguvero.app.MainActivity"
Write-Host "LINGUVERO se instaló y se intentó abrir en el teléfono." -ForegroundColor Green
