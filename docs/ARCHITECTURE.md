# Arquitectura

## Stack

| Capa | Elección |
|---|---|
| Lenguaje | Kotlin 2.0 |
| UI | Jetpack Compose + Material 3 |
| Navegación | Navigation Compose |
| Estado | ViewModel + StateFlow + Compose |
| Persistencia | Room (SQLite) |
| Preferencias | DataStore Preferences |
| Serialización | kotlinx.serialization JSON |
| IA local | llama-kotlin-android 0.1.x (llama.cpp / GGUF) |
| Audio | Android TextToSpeech (italiano) |
| Build | Gradle 8.11 + AGP 8.9 + JDK 17 |
| SDK | min 26, compile 36, target 35 |

## Estructura

```
app/src/main/java/com/linguvero/app/
  AppContainer.kt            // inyección manual, sin Hilt
  LinguveroApplication.kt
  MainActivity.kt
  ai/                        // ModelManager, TutorEngine, LlamaTutorEngine
  data/
    content/                 // modelos JSON y ContentRepository
    local/                   // Room: entidades, DAOs, base de datos
    preferences/             // DataStore
    repository/              // progreso, XP, rachas, repaso
  domain/
    gamification/            // rangos, insignias, misiones
    language/                // catálogo de lenguas y afinidad con el italiano
    lesson/                  // evaluación y normalización de respuestas
    review/                  // SM-2
    tutor/                   // modos, prompts, modelos de chat
  ui/
    audio/                   // TTS italiano
    components/              // sistema visual compartido
    locale/                  // selector de idioma de interfaz
    navigation/              // rutas y NavHost
    screens/                 // onboarding, home, path, lesson, tutor, review, profile, settings
    theme/                   // color, tipografía, formas
```

## Flujo de datos

1. `ContentRepository` lee el manifest y los JSON de `assets` y los cachea en memoria.
2. `LessonViewModel` carga una lección, evalúa respuestas y al terminar llama a `ProgressRepository`.
3. `ProgressRepository` guarda la finalización, actualiza XP/racha/actividad diaria e inserta las tarjetas de repaso en una transacción de Room.
4. `HomeViewModel` y `PathViewModel` combinan flujos de progreso y contenido para mostrar el siguiente paso.
5. `TutorViewModel` carga el modelo GGUF con `LlamaTutorEngine`, construye el prompt según el modo y transmite los tokens a la UI.

## IA local

```
TutorScreen → TutorViewModel → PromptBuilder → LlamaTutorEngine
                                                   ↓
                                            llama-kotlin-android
                                                   ↓
                                              llama.cpp (JNI)
                                                   ↓
                                          modelo GGUF en el teléfono
```

- El modelo se guarda en `filesDir/models`.
- `ModelManager` detecta RAM, contexto recomendado, hilos y modelos instalados.
- En un dispositivo de 4 GB se prefiere el modelo más pequeño; en 6 GB o más, el mayor.
- El contexto se limita a 512/1024/2048/4096 tokens según RAM.
- El prompt incluye nivel, modo, contexto de lección, perfil de lenguas e historial reciente (máximo 8 turnos).
- Antes de responder, `ContentRepository.searchContext` recupera fragmentos relevantes del curso (RAG léxico sin embeddings).
- La generación se puede cancelar desde la UI y la UI se actualiza como máximo cada 120 ms para no recomponer por cada token.
- En modo rápido el contexto baja a 1024; en dispositivos big.LITTLE se usan primero los núcleos grandes.
- No hay llamadas a APIs externas.

## Datos locales

Room guarda:

- `user_stats`: XP, racha, minutos, lecciones, repasos, lecciones perfectas.
- `lesson_completion`: una fila por lección completada.
- `review_cards`: tarjetas SM-2 con facilidad, intervalo y próxima fecha.
- `chat_messages`: historial del tutor.
- `daily_activity`: XP, minutos, lecciones y repasos por día.

`allowBackup=false`: los datos no se copian a Google Backup.

## Diseño

- Colores en `ui/theme/Color.kt`: bosque, marfil, terracota, salvia, oro.
- Tipografía: serif del sistema para títulos editoriales; sans para lectura.
- Componentes propios: botones redondeados, líneas finas, métricas sin tarjetas, hero de la lección.
- Modo claro y oscuro reales; no se usa color dinámico para no perder la identidad.
- Concepto «Il Quaderno LINGUVERO»: líneas finas, numeración editorial, etiquetas monoespaciadas, índice de texto en la barra inferior y correspondencia en lugar de burbujas.
- La app usa `enableEdgeToEdge` y deja que `Scaffold` gestione los insets.

## Idiomas de la interfaz

- Recursos Android en `values/` (inglés por defecto) y `values-es`, `values-pt`, `values-fr`, `values-de`, `values-ar`, `values-ja`.
- `LocaleController` guarda la elección en SharedPreferences, envuelve el contexto de la Activity y recrea la pantalla al cambiar.
- El contenido didáctico **no** se traduce: sigue en italiano.
- Los estilos usan `TextDirection.Content` para que un párrafo italiano siga en LTR dentro de una interfaz árabe RTL.
- Las traducciones se generan desde `scripts/generate_strings.py` para mantener las siete versiones sincronizadas.

## Rendimiento y memoria

- El modelo usa mmap (`useMmap = true`) para que los pesos puedan ser respaldados por archivo.
- `largeHeap=true` ayuda con la presión de memoria, pero no sustituye la comprobación real.
- El tutor se carga bajo demanda, no al arrancar la app.
- Los assets GGUF no se comprimen en el APK (`noCompress`).
- En 4 GB el objetivo es un modelo ≤0,5B con contexto 1024. En 6 GB+, 1,5B con 2048.
- Pendiente: medir con dispositivos reales, no solo con las cifras teóricas.

## Pruebas

- `testDebugUnitTest`: SM-2, gamificación, normalización de respuestas, afinidad lingüística, prompts y serialización/decodificación del contenido real.
- `scripts/validate_content.py`: integridad de IDs, tipos, índices y respuestas.
- Pendiente: tests instrumentados de Room y Compose, benchmarks de inferencia, pruebas en 4 GB.

## Decisiones deliberadas

- **Sin Hilt** en esta etapa: el grafo es pequeño y `AppContainer` es más fácil de leer.
- **Sin imágenes remotas**: todo el contenido visual es local.
- **Contenido en JSON**, no en código: permite revisar, versionar y ampliar lecciones sin recompilar la lógica.
- **Modelo separado del código**: el repositorio no guarda gigabytes; las releases sí pueden incluirlos.
- **La IA es un complemento, no la columna vertebral**: el curso debe funcionar sin modelo.
