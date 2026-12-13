# Seguridad

## Versiones

La rama `main` y la última release reciben correcciones. Las versiones antiguas pueden no recibirlas.

## Cómo informar

No abras un issue público con un fallo de seguridad. Usa un aviso privado de GitHub (Security → Advisories) o contacta con quien mantenga el repositorio por un canal privado.

Incluye:

- versión de LINGUVERO y de Android;
- dispositivo y RAM;
- pasos para reproducir;
- impacto esperado;
- prueba de concepto, si la tienes.

## Alcance

Interesan especialmente:

- fugas de datos locales;
- ejecución de código o manipulación de modelos GGUF importados;
- problemas al instalar actualizaciones;
- exposición de conversaciones o del progreso.

LINGUVERO no tiene servidores ni cuentas. Un modelo GGUF es código/datos de terceros: instala solo modelos de fuentes en las que confíes y respeta sus licencias.

## Buenas prácticas para usuarios

- Descarga APK solo del repositorio oficial de GitHub.
- Comprueba el hash SHA-256 publicado.
- No importes modelos de origen desconocido.
- Las actualizaciones deben conservar el mismo `applicationId` y la misma clave de firma.
