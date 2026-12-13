# Currículo

## 280 horas, no 280 lecciones

La cifra de 280 horas es una estimación de **tiempo activo de aprendizaje**: lecciones, repasos, escucha, lectura y conversación. No incluye mirar vídeos de fondo ni pasar pantallas sin pensar.

| Nivel | Horas previstas | Qué debe poder hacer al terminar |
|---|---:|---|
| A1 | 40 | Presentarse, pedir, comprar, moverse, entender frases cotidianas. |
| A2 | 50 | Contar historias sencillas, manejarse en la ciudad, entender diálogos claros. |
| B1 | 55 | Trabajar, estudiar, viajar y sostener conversaciones con autonomía. |
| B2 | 60 | Argumentar, leer prensa, entender cine y hablar con fluidez razonable. |
| C1 | 45 | Matizar, ironizar, leer literatura contemporánea y discutir temas complejos. |
| C2 | 30 | Usar el italiano con precisión, registro y libertad cultural. |
| **Total** | **280** | |

La distribución no es una ley: A1 y A2 necesitan mucha base guiada; C1 y C2 se benefician de proyectos, lectura y conversación de alta exigencia.

## Anatomía de una lección

Cada lección de 25–35 minutos mezcla, en orden variable:

1. **Apertura:** una situación, una pregunta o una imagen cultural.
2. **Vocabulario:** palabras en contexto, con pronunciación y ejemplo.
3. **Gramática:** explicación breve, tabla solo si aclara, ejemplos.
4. **Lectura:** texto italiano con traducción opcional y glosario.
5. **Escucha:** transcripción oculta, audio TTS y pregunta.
6. **Cultura:** una práctica, un matiz o una historia italiana integrada.
7. **Práctica:** opción múltiple, completar, traducir, ordenar.
8. **Repaso:** semillas de tarjetas que volverán con SM-2.
9. **Con Giulia:** una invitación a conversar, profundizar o traducir.

La lección no termina con una nota. Termina con una frase que puedes llevar contigo y con tarjetas que vuelven cuando conviene.

## Unidades y progresión

Cada unidad agrupa lecciones en torno a una situación y un hilo cultural. Las unidades no son compartimentos estancos: el vocabulario y la gramática reaparecen en repasos y conversaciones.

### A1 Unidad 1: Primi passi

| Lección | Foco lingüístico | Hilo cultural |
|---|---|---|
| Ciao, mi chiamo... | Saludos, presentarse, essere, llamarse, tu/Lei | Saludos, dos besos, piazza y confianza |
| Un caffè, per favore | Pedir, cortesía, números, artículos un/uno/una | El ritual del café, banco vs tavolo, caffè sospeso |
| Dove abiti? | Origen y residencia, presente de abitare/avere, interrogativos | El barrio y la piazza como salón |
| Sfida: Primi passi | Repaso integrado de la unidad | Demostrar lo aprendido sin nota ni castigo |

### Después de A1

A2 abre la vida cotidiana (compras, horarios, familia, transporte); B1 entra en trabajo, estudios y viajes; B2 en argumentación y medios; C1 en literatura, ironía y registro; C2 en precisión y cultura vivida. Cada nivel tendrá sus propias explicaciones y sus propios textos, no una traducción del anterior.

## Cultura integrada

La cultura aparece dentro de cada lección con tres reglas:

- **Práctica, no postal.** «Se paga primero en la cassa» es más útil que «los italianos son alegres».
- **Diversidad.** Italia no es un solo lugar: norte, centro, sur, islas, ciudades, pueblos, migraciones, generaciones.
- **Matiz.** Si algo es costumbre y no ley, se dice. Si varía por región, se dice.

## Evaluación y repaso

- No hay exámenes con nota. Hay retos de unidad y «desafíos» que demuestran lo aprendido sin castigar.
- El repaso espaciado (SM-2) decide cuándo vuelve una tarjeta.
- Las misiones y los retos semanales premian constancia, no perfección.
- Un ejercicio fallado explica el porqué y cuenta para practicar, no para perder.
- La IA propone ejercicios y corrige, pero el contenido troncal está revisado por personas.

## Estado actual

- 4 lecciones A1 completas y validadas (incluida una sfida): 105 minutos.
- 280 horas planificadas en el manifest, distribuidas por nivel.
- A1 Unidad 2 en preparación.
- El resto de niveles se muestra como «In preparazione»; no se simula contenido que no existe.

## Proceso de creación de contenido

```
Idea y objetivos → esbozo lingüístico → revisión didáctica → revisión nativa
→ JSON → validador → prueba en dispositivo → publicación
```

- No se publica una lección generada por IA sin revisión humana.
- El tutor local puede ayudar a redactar propuestas, pero la decisión y la revisión son humanas.
- Cada lección debe pasar `scripts/validate_content.py`.
- El italiano debe ser natural; el español, claro; la cultura, respetuosa.
- Una traducción automática del curso italiano a otro idioma no cuenta como curso nuevo.

## Futuro de la plataforma

LINGUVERO nace con italiano. Un nuevo idioma deberá traer:

- su propia gramática y sus propias explicaciones;
- su propia cultura, textos y audio;
- su propia dificultad de pronunciación;
- su propio modelo o configuración de IA si hace falta.

El código y el formato de contenido son compartidos; el alma del curso, no.
