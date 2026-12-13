# Distribución en GitHub

Objetivo: que cualquiera pueda descargar un APK, verificarlo e instalarlo sin Google Play, sin cuenta y sin pagar.

## Estrategia de artefactos

Un solo APK: el modelo ya no viaja dentro, se descarga en el teléfono la primera vez.

| Artefacto | Contenido | Uso |
|---|---|---|
| `LINGUVERO-<versión>.apk` | Solo la app | Todos los teléfonos compatibles |
| `SHA256SUMS.txt` | Hash SHA-256 del APK | Verificación |

Al abrir el tutor, la app descarga **Qwen3-1.7B** (4 GB de RAM) o **Gemma 4 E2B** (6 GB o más) según el teléfono, con progreso y reanudación. Los `.gguf` no se suben al repositorio ni al release: viven en el almacenamiento interno del teléfono.

## Firma

Un APK de release debe estar firmado. El proyecto lee `keystore.properties` si existe (está ignorado por git):

```properties
storeFile=release/linguvero-release.jks
storePassword=...
keyAlias=linguvero
keyPassword=...
```

Crear la clave una sola vez y **guardarla fuera del repositorio**:

```powershell
keytool -genkeypair -v -keystore release/linguvero-release.jks -alias linguvero -keyalg RSA -keysize 4096 -validity 10000
```

Compilar:

```powershell
.\gradlew.bat assembleRelease
```

El APK aparece en `app/build/outputs/apk/release/`.

> Si pierdes la clave, los usuarios no podrán actualizar conservando sus datos. Haz una copia segura y no la subas nunca a GitHub.

## Publicar una release

1. Sube `versionCode` y `versionName` en `app/build.gradle.kts`.
2. Ejecuta tests, validador y compila.
3. Prueba en al menos un dispositivo real (idealmente 4 GB y 6 GB+).
4. Calcula hashes:

```powershell
Get-FileHash app\build\outputs\apk\release\*.apk -Algorithm SHA256
```

5. Crea un tag (`v0.1.0`) y una release en GitHub.
6. Adjunta APK, `SHA256SUMS.txt` y las licencias/avisos del modelo.
7. Escribe notas claras: qué cambia, qué se ha probado y qué limitaciones hay.

## Instalación para el usuario

1. Descargar el APK desde GitHub Releases.
2. Comprobar el hash si se quiere (opcional, recomendado).
3. Permitir «instalar apps de origen desconocido» para el navegador o gestor de archivos.
4. Instalar. Android puede mostrar un aviso de seguridad: no hay Play Store que verifique la firma.
5. Abrir LINGUVERO. No hay registro.

Actualizar: descargar el APK nuevo e instalar encima. Se conservan los datos si `applicationId` y clave de firma no cambian. El APK de debug (`com.linguvero.app.debug`) es otra app y no comparte datos.

## CI/CD

Un flujo mínimo:

- En cada push/PR: `testDebugUnitTest`, `validate_content.py`, `assembleDebug` y subir el APK como artefacto.
- En un tag: compilar release, firmar con secretos de GitHub Actions y adjuntar a la release.
- Nunca imprimir contraseñas ni subir el keystore al repositorio.

El workflow `.github/workflows/android.yml` incluido compila y prueba en cada push. `.github/workflows/release.yml` prepara un borrador de release al empujar un tag `v*`, siempre que existan los secretos `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS` y `KEY_PASSWORD`.

## Tamaño y almacenamiento

- APK slim: decenas de MB.
- APK con 0,5B: ~450 MB.
- APK con 1,5B: ~1,1 GB.
- El límite por asset de GitHub Releases es amplio para estos tamaños, pero conviene comprobar el límite vigente antes de publicar.
- El usuario necesita espacio libre para el APK **y** para instalarlo.

## Licencias en la release

- Incluir `LICENSE`, `NOTICE.md` y `LICENSES/` en el repositorio.
- Si el APK lleva Qwen, incluir `Apache-2.0.txt` y el aviso de modelo.
- Si el usuario importa Gemma, la app no la distribuye; el usuario asume su licencia.
- No usar logotipos de Alibaba, Google o Meta para sugerir afiliación.

## Fuera de alcance

No se publica en Google Play. F-Droid u otras tiendas libres podrían considerarse más adelante, pero solo si el usuario lo pide y se cumplen sus requisitos.
