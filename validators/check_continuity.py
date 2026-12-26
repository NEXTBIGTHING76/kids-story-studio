#!/usr/bin/env python3
"""Check scene character IDs and locked visual terms using only the standard library."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
BIBLE_PATH = ROOT / "bibles" / "character_visual_dna.json"
DEFAULT_SCENE_DIR = ROOT / "scenes"


def load_bible(path: Path = BIBLE_PATH) -> dict[str, dict[str, Any]]:
    """Return characters keyed by ID, rejecting duplicate IDs and malformed data."""
    data = json.loads(path.read_text(encoding="utf-8"))
    characters = data.get("characters")
    if not isinstance(characters, list):
        raise ValueError(f"{path}: 'characters' must be an array")
    by_id: dict[str, dict[str, Any]] = {}
    for character in characters:
        if not isinstance(character, dict) or not isinstance(character.get("id"), str):
            raise ValueError(f"{path}: every character must have a string id")
        character_id = character["id"]
        if character_id in by_id:
            raise ValueError(f"{path}: duplicate character id {character_id!r}")
        by_id[character_id] = character
    return by_id


def validate_scene(scene: Any, characters: dict[str, dict[str, Any]], source: str = "scene") -> list[str]:
    """Return continuity errors for a parsed scene object."""
    errors: list[str] = []
    if not isinstance(scene, dict):
        return [f"{source}: scene must be a JSON object"]
    scene_id = scene.get("scene_id", source)
    mentioned = scene.get("characters")
    if not isinstance(mentioned, list) or not mentioned:
        return [f"{scene_id}: characters must be a non-empty array"]
    prompt = scene.get("prompt")
    if not isinstance(prompt, str):
        errors.append(f"{scene_id}: prompt must be a string")
        prompt = ""
    prompt_lower = prompt.casefold()
    anchors = scene.get("visual_anchors")
    anchor_set = {item.casefold() for item in anchors if isinstance(item, str)} if isinstance(anchors, list) else set()

    for character_id in mentioned:
        if not isinstance(character_id, str) or character_id not in characters:
            errors.append(f"{scene_id}: unknown character id {character_id!r}")
            continue
        character = characters[character_id]
        for phrase in character.get("anchor_keywords", []):
            if not isinstance(phrase, str):
                continue
            if phrase.casefold() not in prompt_lower:
                errors.append(f"{scene_id}: prompt is missing locked anchor {phrase!r} for {character_id}")
            if phrase.casefold() not in anchor_set:
                errors.append(f"{scene_id}: visual_anchors is missing {phrase!r} for {character_id}")
        for term in character.get("banned_drift_terms", []):
            if isinstance(term, str) and term.casefold() in prompt_lower:
                errors.append(f"{scene_id}: banned drift term {term!r} appears for {character_id}")
    return errors


def check_paths(paths: list[Path], characters: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    scene_files = sorted(path for item in paths for path in (item.rglob("*.json") if item.is_dir() else [item]))
    if not scene_files:
        return ["No scene JSON files found."]
    for path in scene_files:
        try:
            scene = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: cannot read JSON: {exc}")
            continue
        errors.extend(validate_scene(scene, characters, str(path.relative_to(ROOT))))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="scene files or directories; defaults to scenes/*.json")
    args = parser.parse_args(argv)
    paths = args.paths or [DEFAULT_SCENE_DIR]
    paths = [path if path.is_absolute() else ROOT / path for path in paths]
    try:
        characters = load_bible()
        errors = check_paths(paths, characters)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Continuity check failed: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("Continuity check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Continuity check passed ({len(check_paths(paths, characters))} errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())