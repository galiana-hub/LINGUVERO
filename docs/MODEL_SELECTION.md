# Selección del modelo de IA

## Requisitos

- Español como lengua de apoyo, italiano como lengua meta.
- Inferencia **on-device**, sin red.
- Objetivo mínimo: teléfono Android de 4 GB de RAM.
- Distribución libre en GitHub, con licencia clara para el modelo.
- Conversación, explicación, corrección amable y traducción.
- Nada de cuentas, créditos por mensaje ni APIs de pago.

## Candidatos

Tamaños de pesos en Q4_K_M aproximados; el consumo real incluye contexto KV, runtime y la app.

| Modelo | Parámetros | Licencia | Pesos Q4 | Papel |
|---|---:|---|---:|---|
| Qwen2.5-0.5B-Instruct | 0,5B | Apache 2.0 | ~0,4 GB | Descartado: demasiado pequeño para conversar |
| Qwen3-0.6B | 0,6B | Apache 2.0 | ~0,4 GB | Descartado: repetía texto y mezclaba idiomas |
| Qwen2.5-1.5B-Instruct | 1,5B | Apache 2.0 | ~1,0 GB | Alternativa ligera |
| **Qwen3-1.7B** | 1,7B | Apache 2.0 | ~1,1 GB | **Base para todos**; razonamiento desactivado |
| **Gemma 4 E2B** | 2B efectivos | Apache 2.0 | ~2,8 GB | **Máxima calidad en 6 GB+** |
| Gemma 3 1B IT | 1B | Gemma Terms | ~0,7 GB | Descartado: licencia no OSI |
| SmolLM2-1.7B-Instruct | 1,7B | Apache 2.0 | ~1,0 GB | Alternativa abierta; italiano menos probado |

### Qué dicen los números

En un MediaTek Dimensity 900 con Android 13, contexto 4096 y CPU, el proyecto llama.kt midió aproximadamente:

- Qwen2.5-0.5B-Instruct: ~15 tokens/s.
- Gemma-3-1B-it: ~6 tokens/s.
- Qwen3-1.7B: ~5,9 tokens/s (con modo pensamiento activado).

Son cifras orientativas de otro dispositivo y otro contexto. En un teléfono de 4 GB, el límite realista es el contexto y la memoria, no solo la velocidad: un modelo de 1,5B puede cargar y luego ser expulsado por el sistema.

### Pruebas de humo realizadas

Se probaron varios GGUF con llama.cpp en escritorio, no en el Redmi:

- Los modelos de 0,5–0,6B conversan, pero tienden a mezclar idiomas o a confundir su propia identidad. Sirven para respuestas cortas y muy guiadas.
- Prueba real con Qwen3-0.6B en LINGUVERO: ante un «hola, ¿qué puedes hacer?» respondió con párrafos de lecciones repetidos, mezcló español, italiano e inglés y no atendió al mensaje. Es la razón de subir el mínimo a 1,7B.
- Los de 1–1,7B mejoran el italiano, pero siguen inventando reglas gramaticales si se les pregunta sin contexto.
- Gemma 3 1B produjo el italiano más natural en una prueba breve; no es la opción por defecto por su licencia.
- Un fine-tune italiano de 1,5B probado no siguió bien las instrucciones conversacionales.

Estas pruebas no sustituyen una evaluación en el teléfono ni una revisión por personas nativas. El contenido curado es la fuente principal; el modelo es un complemento.

## Cuenta de memoria

En un teléfono de 4 GB:

- Android y servicios: con frecuencia 1,5–2,2 GB.
- Quedan, en el mejor caso, unos 1,8–2,5 GB para la app.
- Qwen3-1.7B Q4 + contexto 1024 + runtime: estimación prudente de 1,5–2,2 GB.
- Gemma 4 E2B Q4_0 + contexto 2048 + runtime: estimación de 3,2–3,8 GB; solo en teléfonos de 6 GB o más.

La app usa mmap para que los pesos puedan ser respaldados por archivo, pero el KV cache y el runtime son memoria anónima. La compatibilidad con 4 GB **debe comprobarse en hardware real**; las cifras anteriores no son una garantía.

## Decisión actual

1. **Qwen3-1.7B Q4_K_M para todos**: mínimo coherente para conversar, ~1,1 GB, con razonamiento desactivado (`/no_think`).
2. **Gemma 4 E2B Q4_0 en teléfonos de 6 GB o más**: el modelo más capaz, Apache 2.0, ~2,8 GB. La app lo elige automáticamente según la RAM.
3. **Descarga bajo demanda**: el APK no lleva el modelo. Se descarga al abrir el tutor (automático con wifi, un botón con datos móviles), con progreso y reanudación.
4. **Importación libre**: cualquier GGUF compatible con llama.cpp, desde Ajustes.
5. **Calidad honesta**: incluso 1,7B se equivoca en gramática fina. El contenido curado manda; el tutor es un complemento, no un oráculo.

La app elige el modelo recomendado según la RAM y, si no está instalado, usa el que haya. Si no hay modelo, las lecciones siguen funcionando; el tutor guía la descarga.

## Runtime

- [llama-kotlin-android](https://github.com/CodeShipping/llama-kotlin-android) 0.1.x, MIT, publicado en Maven Central.
- Envuelve llama.cpp/ggml y ofrece carga, chat template, streaming y cancelación en Kotlin.
- Soporta `arm64-v8a` y `x86_64`; Android 8+.
- Ventaja: no obliga a LINGUVERO a mantener su propio puente JNI ni un NDK propio en la primera etapa.
- Riesgo: proyecto joven. Debe fijarse la versión y probarse cada actualización. La abstracción `TutorEngine` permite cambiarlo en el futuro.

## Distribución y licencias

- Qwen3 y Gemma 4: Apache 2.0. Se pueden redistribuir; incluye la licencia, conserva avisos y no uses sus marcas como si LINGUVERO estuviera afiliado a Alibaba o Google.
- Los `.gguf` no se versionan en git: se descargan en el teléfono desde Hugging Face o los importa el usuario.
- El APK ya no incluye modelo, así que pesa solo lo que ocupa la app.
- El APK se publica firmado; el usuario debe poder verificar el hash SHA-256.

## Evaluación pendiente

Antes de afirmar que el tutor «funciona en 4 GB», hay que probar en un teléfono real:

1. RAM disponible antes de cargar.
2. Carga correcta y tiempo de carga.
3. Tokens/s en conversación de 3 turnos.
4. Memoria pico y si el sistema mata el proceso.
5. Temperatura y batería tras 10 minutos.
6. Calidad en italiano A1/A2 y correcciones en español.

También hace falta un conjunto de evaluación bilingüe (gramática, matices, cultura, seguridad) revisado por personas, no solo impresiones subjetivas.
