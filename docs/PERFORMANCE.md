# Rendimiento

## Lo que se ha ajustado

- **Streaming del tutor con límite de refresco:** la UI no se recompone por cada token; como máximo cada 120 ms. El texto final se publica siempre.
- **Auto-scroll sin animación por token:** solo al añadir un mensaje o al terminar la generación. Antes se animaba el scroll en cada token.
- **Núcleos grandes:** en CPU big.LITTLE se detectan los núcleos de mayor frecuencia (`cpuinfo_max_freq`) y se usa su número para generar, en lugar de repartir el trabajo entre núcleos lentos.
- **Respuestas acotadas:** `maxTokens` depende del contexto (128–256), suficiente para respuestas de tutor de 2–5 frases.
- **Contexto según RAM:** 1024 tokens en 4 GB, 2048 en 6 GB, 4096 en 8 GB+.
- **Modo rápido:** opción en Ajustes que fuerza contexto 1024 incluso en un teléfono con más RAM.
- **mmap del modelo:** los pesos pueden quedar respaldados por archivo; no se bloquean en RAM (`useMlock = false`).
- **Copia del modelo:** buffer de 8 MB y archivo `.part` para no dejar modelos a medias.
- **Prompts con presupuesto:** el historial se recorta según el contexto del dispositivo.
- **APK con R8:** la vista previa de release es más rápida y más pequeña que la debug.

## Qué puede seguir sintiéndose lento

1. **Primera instalación del modelo:** copiar ~378 MB desde el APK al almacenamiento privado tarda. Solo ocurre una vez.
2. **Carga inicial del modelo:** llama.cpp debe mapear el GGUF y crear el contexto.
3. **Generación en un 0,6B:** depende del chip, la temperatura y los hilos. Un modelo mayor será más lento.
4. **Build debug:** Compose sin R8 es más lento. Para probar rendimiento usa la vista previa de release.

## Cómo medir en el teléfono

```powershell
adb shell dumpsys meminfo com.linguvero.app
adb shell dumpsys gfxinfo com.linguvero.app
adb logcat -s AndroidRuntime:E llama.cpp:* LlamaKt:*
```

Para comparar:

- Tiempo hasta el primer token.
- Tokens por segundo percibidos (o tiempo total de una respuesta de 3 frases).
- Memoria PSS antes y después de cargar el modelo.
- Si el sistema mata el proceso al cargar (Low Memory Killer).
- Temperatura y batería tras 10 minutos.

## Objetivos

| Dispositivo | Modelo | Contexto | Expectativa |
|---|---|---:|---|
| 4 GB | Qwen3-1.7B Q4 | 1024 | Uso básico; comprobar en hardware real |
| 6 GB | Qwen3-1.7B o Gemma 4 E2B | 1024–2048 | Confortable |
| 8 GB+ | Gemma 4 E2B | 2048–4096 | Mejor calidad |

Las cifras son objetivos de ingeniería, no promesas medidas. Falta la prueba en dispositivos reales.
