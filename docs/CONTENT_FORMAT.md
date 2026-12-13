# Formato del contenido

El curso vive en `app/src/main/assets/content/italian/` y se lee con `kotlinx.serialization`. Todo es JSON UTF-8.

## Manifest

`manifest.json` describe el curso y sus niveles.

```json
{
  "id": "italian",
  "language": "it",
  "title": "Italiano",
  "subtitle": "Dall'A1 al C2, con l'Italia dentro.",
  "version": 1,
  "updatedAt": "2026-12-10",
  "levels": [
    {
      "id": "a1",
      "code": "A1",
      "title": "Sopravvivere in Italia",
      "description": "Primeras palabras...",
      "estimatedHours": 40,
      "isAvailable": true,
      "units": [
        {
          "id": "a1-u1",
          "title": "Primi passi",
          "subtitle": "Presentarti, salutare...",
          "lessons": [
            {
              "id": "a1-u1-l01",
              "title": "Ciao, mi chiamo...",
              "file": "content/italian/a1/u1/l01.json",
              "durationMinutes": 28
            }
          ]
        }
      ]
    }
  ]
}
```

Reglas:

- IDs únicos entre niveles, unidades y lecciones.
- `file` es relativo a `app/src/main/assets/`.
- `durationMinutes` coincide con el de la lección.
- La suma de `estimatedHours` es 280.
- Un nivel sin contenido disponible se marca `isAvailable: false` y puede tener `units: []`.

## Lección

```json
{
  "id": "a1-u1-l01",
  "level": "A1",
  "unitId": "a1-u1",
  "title": "Ciao, mi chiamo...",
  "subtitle": "Presentarti e salutare con naturalezza",
  "durationMinutes": 28,
  "objectives": ["Saludar...", "Presentarte..."],
  "blocks": [],
  "aiPrompts": [
    { "title": "Preséntate", "mode": "conversar", "prompt": "Ciao! Presentati..." }
  ],
  "cultureThread": "Saludos y confianza."
}
```

- `level`: A1, A2, B1, B2, C1 o C2.
- `blocks`: lista ordenada; los IDs de bloque son únicos dentro de la lección.
- `aiPrompts[].mode`: `conversar`, `aprender` o `traducir`.
- `cultureThread`: una frase breve para la pantalla de inicio.

## Bloques

El discriminador polimórfico es `type`.

### `explanation`

```json
{
  "type": "explanation",
  "id": "b01",
  "title": "Il tuo primo italiano",
  "body": "Párrafo uno.\n\nPárrafo dos.",
  "examples": [
    { "italian": "Ciao!", "spanish": "¡Hola!", "note": "Informal." }
  ]
}
```

### `vocabulary`

```json
{
  "type": "vocabulary",
  "id": "b02",
  "title": "Le prime parole",
  "words": [
    {
      "italian": "buongiorno",
      "spanish": "buenos días",
      "pronunciation": "buon-yor-no",
      "example": "Buongiorno, signora.",
      "exampleSpanish": "Buenos días, señora."
    }
  ]
}
```

### `grammar`

```json
{
  "type": "grammar",
  "id": "b03",
  "title": "Essere",
  "explanation": "Explicación breve.",
  "tables": [
    {
      "title": "Essere",
      "headers": ["Persona", "Forma"],
      "rows": [["io", "sono"], ["tu", "sei"]]
    }
  ],
  "examples": [{ "italian": "Sono Ana.", "spanish": "Soy Ana." }],
  "tip": "Con desconocidos usa Lei."
}
```

### `reading`

```json
{
  "type": "reading",
  "id": "b04",
  "title": "Alla scuola",
  "text": "Testo italiano...",
  "translation": "Traducción opcional...",
  "glossary": [{ "italian": "quartiere", "spanish": "barrio" }],
  "question": "¿Quién es la profesora?",
  "options": ["Ana", "Giulia"],
  "correctIndex": 1,
  "explanation": "Giulia dice «sono la professoressa»."
}
```

`correctIndex` es 0-based. Si hay pregunta, debe haber al menos dos opciones y un índice válido.

### `listening`

```json
{
  "type": "listening",
  "id": "b05",
  "title": "Ascolta",
  "transcript": "Texto que leerá el TTS.",
  "translation": "Traducción opcional.",
  "instructions": "Escucha dos veces.",
  "question": "¿Dónde vive Luca?",
  "options": ["Roma", "Firenze"],
  "correctIndex": 1,
  "explanation": "Luca dice «di Firenze»."
}
```

No se incluye audio binario: el transcript se lee con el TTS italiano del sistema. Si no hay voz instalada, la UI lo explica.

### `culture`

```json
{
  "type": "culture",
  "id": "b06",
  "title": "Il rito del caffè",
  "body": "Texto en español con ejemplos italianos.",
  "curiosity": "El caffè sospeso..."
}
```

### `exercise`

```json
{
  "type": "exercise",
  "id": "b07",
  "exercise": { "type": "multiple_choice", "prompt": "...", "options": ["..."], "correctIndex": 0, "explanation": "..." }
}
```

#### `multiple_choice`

- `prompt`, `options` (≥2), `correctIndex` 0-based, `explanation`.

#### `fill_blank`

- `prompt`, `sentence` con `___`, `answers` (lista de formas aceptadas), `hint` opcional, `explanation`.

#### `translate`

- `prompt`, `source`, `direction` (`es-it` o `it-es`), `acceptedAnswers` (lista no vacía), `explanation`.
- La comparación ignora mayúsculas, acentos, espacios de más y puntuación básica; aun así conviene incluir variantes naturales.

#### `order_words`

- `prompt`, `words`, `correctOrder` (debe usar exactamente las mismas palabras), `translation`, `explanation`.

### `review`

```json
{
  "type": "review",
  "id": "b08",
  "title": "Da portare con te",
  "items": [
    { "front": "buongiorno", "back": "buenos días", "context": "Saludo de la mañana." }
  ]
}
```

Estas tarjetas se insertan en el repaso espaciado al completar la lección.

## Validación

```powershell
python scripts/validate_content.py
```

El validador comprueba IDs, tipos, índices, archivos, respuestas y que el manifest sume 280 horas. No sustituye una revisión lingüística.

## Estilo

- Italiano natural y nivelado; español claro, no calcado.
- Ejemplos con contexto, no frases huérfanas.
- Nada de estereotipos. Cultura concreta, regional y matizada.
- Nunca publiques una lección generada por IA sin revisión humana.
