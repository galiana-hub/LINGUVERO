# Diseño

## Concepto: «Il Quaderno LINGUVERO»

No es un asistente con burbujas y tarjetas: es un cuaderno de viaje italiano, impreso con cuidado. La interfaz se parece a un libro de texto editorial, a una guía de viaje y a un cuaderno de notas, no a un panel de IA.

## Principios

1. **Papel, no tarjetas.** Las secciones se separan con líneas finas, espacio y numeración, no con cajas redondeadas.
2. **Tinta, no degradados.** Verde bosque, marfil y terracota. Sin neones ni efectos “tech”.
3. **Márgenes que hablan.** Números romanos, capítulos (`I`, `II`, `III`), notas al margen y metadatos en monoespaciada.
4. **Serif para la voz, sans para leer, mono para el índice.** Los títulos tienen voz de libro; las etiquetas parecen un índice impreso.
5. **Botones con sello.** Rectángulos cortos, texto en mayúsculas y borde terracota; no píldoras genéricas.
6. **La conversación es correspondencia.** Los mensajes no son burbujas: son entradas con un nombre, una línea y una voz.
7. **Nada de emojis como decoración.** Símbolos tipográficos, números y palabras.
8. **Menos interfaz, más página.** El contenido respira; la navegación es un índice de texto.

## Paleta

| Nombre | Claro | Uso |
|---|---|---|
| Verde bosque | `#1E3B2A` | Tinta principal, acciones |
| Marfil | `#F6F0E2` | Papel |
| Terracota | `#C06A4A` | Acentos, anotaciones, progreso |
| Salvia | `#8FA893` | Elementos secundarios |
| Oro | `#D7A84A` | Detalles sobre fondo oscuro |

En modo oscuro, el papel se vuelve verde noche (`#0C1510`) y la tinta marfil; la identidad no cambia.

## Tipografía

- **Serif del sistema** para titulares y citas.
- **Sans del sistema** para lectura larga.
- **Monoespaciada** para etiquetas, metadatos, porcentajes y el índice inferior.

Más adelante se pueden empaquetar Fraunces y Manrope (OFL) sin cambiar la estructura.

## Idiomas y dirección

La interfaz existe en español, inglés, portugués, francés, alemán, árabe y japonés. El árabe se compone en RTL, pero los párrafos de contenido italiano usan `TextDirection.Content`: el texto decide su dirección por su propio contenido. La cultura italiana no se gira cuando la interfaz está en árabe.

Las traducciones son una primera pasada y necesitan revisión nativa. El contenido de las lecciones no se traduce: sigue en italiano.

## Navegación

La barra inferior es un índice impreso: `01 HOY`, `02 RUTA`, `03 TUTOR`, `04 REPASO`, `05 PERFIL`. Sin iconos, sin indicador en forma de píldora. La sección activa se marca con un punto y una línea terracota.

## Pantallas

- **Hoy:** portada del cuaderno. Saludo, registro de racha/XP/rango, próximo capítulo, misión del día, cultura y palabra del día.
- **Ruta:** índice de niveles; los niveles futuros se muestran como «en preparación».
- **Lección:** bloques de lectura, gramática, cultura y práctica; el progreso es una línea, no una barra de videojuego.
- **Giulia:** correspondencia con tres modos; el modo se elige como un capítulo, no como un *toggle*.
- **Repaso:** una tarjeta cada vez; calificar no es castigar.
- **Perfil:** pasaporte de aprendizaje; insignias como sellos, no como medallas de plástico.

## Movimiento

Poco y con intención: transiciones cortas, progreso que avanza, nada que rebote. La velocidad también es diseño.

## Evitar

- Tarjetas blancas flotantes por todas partes.
- Degradados morados, glassmorphism o estética de asistente genérico.
- Emojis decorativos, avatares circulares de IA.
- Barras de XP gigantes y confeti constante.
- Copiar el lenguaje visual de Duolingo, Babbel o Busuu.
