#!/usr/bin/env python3
"""Valida el contenido de LINGUVERO antes de empaquetarlo.

Uso:
    python scripts/validate_content.py
    python scripts/validate_content.py ruta/al/manifest.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "app" / "src" / "main" / "assets" / "content" / "italian" / "manifest.json"
VALID_MODES = {"conversar", "aprender", "traducir"}
VALID_BLOCK_TYPES = {
    "explanation", "vocabulary", "grammar", "reading",
    "listening", "culture", "exercise", "review",
}
VALID_EXERCISES = {"multiple_choice", "fill_blank", "translate", "order_words"}


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.lessons = 0
        self.blocks = 0
        self.exercises = 0
        self.minutes = 0

    def error(self, path: Path, message: str) -> None:
        self.errors.append(f"{path.relative_to(ROOT)}: {message}")

    def load(self, path: Path) -> Any:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            self.errors.append(f"{path}: archivo no encontrado")
        except json.JSONDecodeError as exc:
            self.errors.append(f"{path}: JSON inválido ({exc})")
        return None

    def validate(self, manifest_path: Path) -> None:
        manifest = self.load(manifest_path)
        if not isinstance(manifest, dict):
            return

        levels = manifest.get("levels", [])
        if not levels:
            self.errors.append("manifest.json: no hay niveles")
        level_ids: set[str] = set()
        lesson_ids: set[str] = set()
        unit_ids: set[str] = set()
        planned_hours = 0

        for level in levels:
            level_id = level.get("id", "")
            if not level_id or level_id in level_ids:
                self.errors.append(f"manifest.json: nivel duplicado o vacío: {level_id!r}")
            level_ids.add(level_id)
            planned_hours += int(level.get("estimatedHours", 0))
            for unit in level.get("units", []):
                unit_id = unit.get("id", "")
                if not unit_id or unit_id in unit_ids:
                    self.errors.append(f"manifest.json: unidad duplicada o vacía: {unit_id!r}")
                unit_ids.add(unit_id)
                for summary in unit.get("lessons", []):
                    lesson_id = summary.get("id", "")
                    if not lesson_id or lesson_id in lesson_ids:
                        self.errors.append(f"manifest.json: lección duplicada o vacía: {lesson_id!r}")
                    lesson_ids.add(lesson_id)
                    file = summary.get("file")
                    if not file:
                        self.errors.append(f"manifest.json: la lección {lesson_id} no tiene archivo")
                        continue
                    self.validate_lesson(ROOT / "app/src/main/assets" / file, level_id, unit_id, lesson_id, summary)

        if planned_hours != 280:
            self.errors.append(f"manifest.json: se planificaron {planned_hours} horas, no 280")

    def validate_lesson(self, path: Path, level: str, unit: str, lesson_id: str, summary: dict) -> None:
        lesson = self.load(path)
        if not isinstance(lesson, dict):
            return
        self.lessons += 1
        if lesson.get("id") != lesson_id:
            self.error(path, f"id {lesson.get('id')!r} no coincide con {lesson_id!r}")
        if lesson.get("level") != level.upper():
            self.error(path, f"level {lesson.get('level')!r} no coincide con {level.upper()!r}")
        if lesson.get("unitId") != unit:
            self.error(path, f"unitId {lesson.get('unitId')!r} no coincide con {unit!r}")
        duration = int(lesson.get("durationMinutes", 0))
        if duration <= 0:
            self.error(path, "durationMinutes debe ser positivo")
        if duration != int(summary.get("durationMinutes", duration)):
            self.error(path, "durationMinutes no coincide con el manifest")
        self.minutes += duration
        if not lesson.get("objectives"):
            self.error(path, "faltan objetivos")
        if not lesson.get("blocks"):
            self.error(path, "no hay bloques")

        seen_ids: set[str] = set()
        for index, block in enumerate(lesson.get("blocks", [])):
            self.blocks += 1
            block_id = block.get("id", "")
            if not block_id or block_id in seen_ids:
                self.error(path, f"bloque {index}: id duplicado o vacío {block_id!r}")
            seen_ids.add(block_id)
            block_type = block.get("type")
            if block_type not in VALID_BLOCK_TYPES:
                self.error(path, f"bloque {index}: tipo desconocido {block_type!r}")
                continue
            if block_type == "reading":
                self.validate_question(path, block, index, require_question=False)
            elif block_type == "listening":
                for field in ("transcript", "instructions", "question", "options", "correctIndex"):
                    if field not in block:
                        self.error(path, f"bloque {index}: listening sin {field}")
                self.validate_question(path, block, index, require_question=True)
            elif block_type == "exercise":
                self.exercises += 1
                self.validate_exercise(path, block.get("exercise", {}), index)
            elif block_type == "review":
                if not block.get("items"):
                    self.error(path, f"bloque {index}: review sin items")
                for item in block.get("items", []):
                    if not item.get("front") or not item.get("back"):
                        self.error(path, f"bloque {index}: review con front/back vacío")
            elif block_type == "vocabulary":
                if not block.get("words"):
                    self.error(path, f"bloque {index}: vocabulario vacío")

        for prompt in lesson.get("aiPrompts", []):
            if prompt.get("mode") not in VALID_MODES:
                self.error(path, f"aiPrompt con modo inválido: {prompt.get('mode')!r}")

    def validate_question(self, path: Path, block: dict, index: int, require_question: bool) -> None:
        correct = block.get("correctIndex")
        options = block.get("options", [])
        if require_question and not block.get("question"):
            self.error(path, f"bloque {index}: falta la pregunta")
        if correct is not None:
            if not options:
                self.error(path, f"bloque {index}: hay correctIndex pero no options")
            elif not isinstance(correct, int) or not (0 <= correct < len(options)):
                self.error(path, f"bloque {index}: correctIndex fuera de rango")

    def validate_exercise(self, path: Path, exercise: dict, index: int) -> None:
        kind = exercise.get("type")
        if kind not in VALID_EXERCISES:
            self.error(path, f"bloque {index}: ejercicio desconocido {kind!r}")
            return
        if kind == "multiple_choice":
            options = exercise.get("options", [])
            correct = exercise.get("correctIndex")
            if len(options) < 2:
                self.error(path, f"bloque {index}: multiple_choice necesita al menos 2 opciones")
            if not isinstance(correct, int) or not (0 <= correct < len(options)):
                self.error(path, f"bloque {index}: multiple_choice con correctIndex inválido")
        elif kind == "fill_blank":
            if not exercise.get("answers"):
                self.error(path, f"bloque {index}: fill_blank sin respuestas")
            if "___" not in exercise.get("sentence", ""):
                self.error(path, f"bloque {index}: la frase no contiene ___")
        elif kind == "translate":
            if not exercise.get("acceptedAnswers"):
                self.error(path, f"bloque {index}: translate sin respuestas aceptadas")
        elif kind == "order_words":
            words = exercise.get("words", [])
            order = exercise.get("correctOrder", [])
            if not words or not order:
                self.error(path, f"bloque {index}: order_words incompleto")
            elif sorted(words) != sorted(order):
                self.error(path, f"bloque {index}: correctOrder no usa exactamente las mismas palabras")

    def report(self) -> int:
        if self.errors:
            print(f"✗ {len(self.errors)} problema(s):\n")
            for error in self.errors:
                print(f"  - {error}")
            return 1
        hours = self.minutes / 60
        print("✓ Contenido válido")
        print(f"  {self.lessons} lecciones · {self.blocks} bloques · {self.exercises} ejercicios")
        print(f"  {self.minutes} minutos disponibles ({hours:.1f} h)")
        return 0


def main() -> int:
    manifest = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_MANIFEST
    validator = Validator()
    validator.validate(manifest)
    return validator.report()


if __name__ == "__main__":
    raise SystemExit(main())
