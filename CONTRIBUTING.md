# Contribuir a LINGUVERO

Grazie! LINGUVERO se construye con cuidado: código claro, contenido revisado y respeto por quien aprende.

## Antes de abrir un PR

```powershell
python scripts/generate_strings.py
.\gradlew.bat testDebugUnitTest
.\gradlew.bat assembleDebug
python scripts/validate_content.py
```

No edites los `strings.xml` a mano: se generan desde `scripts/generate_strings.py` para mantener las siete lenguas sincronizadas. Si añades texto de interfaz, añade las traducciones (o deja el fallback inglés de forma consciente) y vuelve a generar.

## Código

- Kotlin, Jetpack Compose y Material 3 con la identidad de `ui/theme`.
- Mantén la separación `data` / `domain` / `ui`.
- Nada de dependencias nuevas sin una razón concreta. La app debe seguir funcionando sin conexión.
- No añadas analítica, anuncios, cuentas ni servicios en la nube.
- Si tocas repaso espaciado, gamificación o lógica de ejercicios, añade o actualiza tests.

## Contenido

Cada lección es un JSON válido descrito en [docs/CONTENT_FORMAT.md](docs/CONTENT_FORMAT.md). Para añadir una lección:

1. Crea `app/src/main/assets/content/italian/<nivel>/<unidad>/<id>.json`.
2. Añádela al `manifest.json` con su ruta, duración y título.
3. Ejecuta `python scripts/validate_content.py`.
4. Revisa el italiano con atención (idealmente con una persona nativa o con una fuente fiable).
5. Revisa que la explicación en español sea natural, no una traducción automática.

### Voz y cultura

- La cultura se integra en la lección, no se mete en un cajón aparte.
- Evita estereotipos («los italianos son...»). Habla de prácticas, contextos, regiones y variación.
- Distingue la lengua estándar del registro informal y de las diferencias regionales.
- Los errores del alumno se explican sin humillación: qué pasó, cuál es la forma natural y por qué.
- No inventes datos, etimologías ni costumbres. Si no estás seguro, cita una fuente o no lo incluyas.

### Niveles

- A1–A2: frases cortas, vocabulario concreto, mucha repetición útil.
- B1–B2: textos y conversaciones más largos, argumentación sencilla, matices.
- C1–C2: registro, ironía, literatura, precisión y contexto cultural.

No traduzcas el mismo curso a otro idioma: cada lengua necesita sus explicaciones, su gramática, su cultura y sus ejemplos.

## Licencia de las contribuciones

Al enviar código aceptas que se publique bajo GPL-3.0. Al enviar contenido aceptas que se publique bajo CC BY-SA 4.0. No envíes material de terceros sin permiso y sin indicar su licencia.

## Informar de un problema

Incluye versión de Android, modelo de teléfono, RAM aproximada, modelo GGUF (si aplica), pasos para reproducir y qué esperabas que ocurriera. Nunca adjuntes conversaciones personales ni claves.
