#!/usr/bin/env python3
"""Build a validated, reflowable EPUB 3 from a JSON manuscript."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DC_NS = "http://purl.org/dc/elements/1.1/"
OPF_NS = "http://www.idpf.org/2007/opf"
CONTAINER_NS = "urn:oasis:names:tc:opendocument:xmlns:container"
ET.register_namespace("dc", DC_NS)
ET.register_namespace("opf", OPF_NS)


class ManuscriptError(ValueError):
    """Raised when the source manuscript is incomplete or unsafe to package."""


def _required_text(data: dict[str, Any], field: str, location: str) -> str:
    value = data.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ManuscriptError(f"{location}: {field!r} must be a non-empty string")
    return value.strip()


def validate_manuscript(data: Any) -> dict[str, Any]:
    """Validate required EPUB metadata and normalize chapter text."""
    if not isinstance(data, dict):
        raise ManuscriptError("manuscript root must be a JSON object")

    normalized = {
        field: _required_text(data, field, "manuscript")
        for field in ("book_id", "title", "author", "language", "identifier", "description")
    }
    if not SLUG.fullmatch(normalized["book_id"]):
        raise ManuscriptError("manuscript: 'book_id' must be lowercase words separated by hyphens")
    if not re.fullmatch(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*", normalized["language"]):
        raise ManuscriptError("manuscript: 'language' must be a BCP 47-style language tag")
    for optional in ("subtitle", "publisher", "rights"):
        value = data.get(optional, "")
        if not isinstance(value, str):
            raise ManuscriptError(f"manuscript: {optional!r} must be a string")
        normalized[optional] = value.strip()

    chapters = data.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        raise ManuscriptError("manuscript: 'chapters' must be a non-empty array")
    normalized_chapters = []
    ids: set[str] = set()
    for index, chapter in enumerate(chapters, start=1):
        location = f"chapters[{index - 1}]"
        if not isinstance(chapter, dict):
            raise ManuscriptError(f"{location}: chapter must be an object")
        chapter_id = _required_text(chapter, "id", location)
        if not SLUG.fullmatch(chapter_id):
            raise ManuscriptError(f"{location}: 'id' must be lowercase words separated by hyphens")
        if chapter_id in ids:
            raise ManuscriptError(f"{location}: duplicate chapter id {chapter_id!r}")
        ids.add(chapter_id)
        title = _required_text(chapter, "title", location)
        paragraphs = chapter.get("paragraphs")
        if not isinstance(paragraphs, list) or not paragraphs:
            raise ManuscriptError(f"{location}: 'paragraphs' must be a non-empty array")
        clean_paragraphs = []
        for paragraph_index, paragraph in enumerate(paragraphs, start=1):
            if not isinstance(paragraph, str) or not paragraph.strip():
                raise ManuscriptError(
                    f"{location}: paragraph {paragraph_index} must be a non-empty string"
                )
            clean_paragraphs.append(paragraph.strip())
        characters = chapter.get("characters", [])
        if not isinstance(characters, list) or any(
            not isinstance(character, str) or not SLUG.fullmatch(character)
            for character in characters
        ):
            raise ManuscriptError(f"{location}: 'characters' must be an array of character IDs")
        normalized_chapters.append(
            {"id": chapter_id, "title": title, "paragraphs": clean_paragraphs}
        )
    normalized["chapters"] = normalized_chapters
    return normalized


def _xhtml(title: str, content: str, language: str) -> str:
    safe_title = escape(title)
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" '
        'xmlns:epub="http://www.idpf.org/2007/ops" '
        f'xml:lang="{escape(language, quote=True)}" lang="{escape(language, quote=True)}">\n'
        "<head>\n"
        f'<title>{safe_title}</title>\n'
        '<meta charset="utf-8" />\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1" />\n'
        '<link rel="stylesheet" type="text/css" href="styles.css" />\n'
        "</head>\n"
        f"<body>\n{content}\n</body>\n</html>\n"
    )


def _package_opf(book: dict[str, Any], modified: str) -> bytes:
    package = ET.Element(
        f"{{{OPF_NS}}}package",
        {"version": "3.0", "unique-identifier": "book-id", "xml:lang": book["language"]},
    )
    metadata = ET.SubElement(package, f"{{{OPF_NS}}}metadata")
    for tag, text, attrs in (
        ("identifier", book["identifier"], {"id": "book-id"}),
        ("title", book["title"], {}),
        ("language", book["language"], {}),
        ("creator", book["author"], {}),
        ("description", book["description"], {}),
    ):
        ET.SubElement(metadata, f"{{{DC_NS}}}{tag}", attrs).text = text
    if book["publisher"]:
        ET.SubElement(metadata, f"{{{DC_NS}}}publisher").text = book["publisher"]
    if book["rights"]:
        ET.SubElement(metadata, f"{{{DC_NS}}}rights").text = book["rights"]
    ET.SubElement(
        metadata,
        f"{{{OPF_NS}}}meta",
        {"property": "dcterms:modified"},
    ).text = modified

    manifest = ET.SubElement(package, f"{{{OPF_NS}}}manifest")
    ET.SubElement(
        manifest,
        f"{{{OPF_NS}}}item",
        {"id": "nav", "href": "nav.xhtml", "media-type": "application/xhtml+xml", "properties": "nav"},
    )
    ET.SubElement(
        manifest,
        f"{{{OPF_NS}}}item",
        {"id": "styles", "href": "styles.css", "media-type": "text/css"},
    )
    ET.SubElement(
        manifest,
        f"{{{OPF_NS}}}item",
        {"id": "title-page", "href": "title.xhtml", "media-type": "application/xhtml+xml"},
    )
    for chapter in book["chapters"]:
        ET.SubElement(
            manifest,
            f"{{{OPF_NS}}}item",
            {
                "id": chapter["id"],
                "href": f"{chapter['id']}.xhtml",
                "media-type": "application/xhtml+xml",
            },
        )

    spine = ET.SubElement(package, f"{{{OPF_NS}}}spine")
    ET.SubElement(spine, f"{{{OPF_NS}}}itemref", {"idref": "title-page"})
    for chapter in book["chapters"]:
        ET.SubElement(spine, f"{{{OPF_NS}}}itemref", {"idref": chapter["id"]})
    return ET.tostring(package, encoding="utf-8", xml_declaration=True)


def build_epub(manuscript_path: Path, output_path: Path) -> Path:
    """Build a valid, reflowable EPUB 3 archive and return its output path."""
    try:
        raw = json.loads(manuscript_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ManuscriptError(f"{manuscript_path}: invalid JSON: {exc}") from exc
    book = validate_manuscript(raw)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    container = (
        '<?xml version="1.0"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:'
        'xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" '
        'media-type="application/oebps-package+xml"/></rootfiles></container>'
    )
    nav_items = "".join(
        f'<li><a href="{chapter["id"]}.xhtml">{escape(chapter["title"])}</a></li>'
        for chapter in book["chapters"]
    )
    nav = _xhtml(
        f"Contents — {book['title']}",
        f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>{nav_items}</ol></nav>',
        book["language"],
    )
    title_content = (
        '<section class="titlepage" epub:type="titlepage">'
        f'<h1>{escape(book["title"])}</h1>'
        + (f"<p>{escape(book['subtitle'])}</p>" if book["subtitle"] else "")
        + f'<p class="byline">{escape(book["author"])}</p>'
        f'<p class="description">{escape(book["description"])}</p>'
        "</section>"
    )
    stylesheet = (
        "html { line-height: 1.6; }\n"
        "body { margin: 5%; font-family: serif; }\n"
        "h1 { line-height: 1.2; margin: 0 0 1em; }\n"
        "p { margin: 0 0 1em; }\n"
        ".byline { margin-top: 2em; }\n"
        ".description { font-style: italic; }\n"
        ".titlepage { text-align: center; margin-top: 20vh; }\n"
    )

    with zipfile.ZipFile(output_path, "w") as archive:
        archive.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        archive.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        archive.writestr(
            "OEBPS/content.opf",
            _package_opf(book, modified),
            compress_type=zipfile.ZIP_DEFLATED,
        )
        archive.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        archive.writestr("OEBPS/styles.css", stylesheet, compress_type=zipfile.ZIP_DEFLATED)
        archive.writestr("OEBPS/title.xhtml", _xhtml(book["title"], title_content, book["language"]))
        for chapter in book["chapters"]:
            paragraphs = "".join(f"<p>{escape(text)}</p>" for text in chapter["paragraphs"])
            content = (
                f'<section epub:type="chapter" id="{chapter["id"]}">'
                f"<h1>{escape(chapter['title'])}</h1>{paragraphs}</section>"
            )
            archive.writestr(
                f"OEBPS/{chapter['id']}.xhtml",
                _xhtml(chapter["title"], content, book["language"]),
                compress_type=zipfile.ZIP_DEFLATED,
            )
    return output_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path, help="path to a JSON manuscript")
    parser.add_argument(
        "--output",
        type=Path,
        help="output EPUB path (default: exports/<book_id>.epub)",
    )
    args = parser.parse_args(argv)
    manuscript_path = args.manuscript if args.manuscript.is_absolute() else ROOT / args.manuscript
    try:
        if args.output:
            output_path = args.output if args.output.is_absolute() else ROOT / args.output
            # Resolve the default output name from validated manuscript metadata.
            raw = json.loads(manuscript_path.read_text(encoding="utf-8"))
            book_id = validate_manuscript(raw)["book_id"]
        else:
            raw = json.loads(manuscript_path.read_text(encoding="utf-8"))
            book_id = validate_manuscript(raw)["book_id"]
            output_path = ROOT / "exports" / f"{book_id}.epub"
        built = build_epub(manuscript_path, output_path)
    except (OSError, json.JSONDecodeError, ManuscriptError) as exc:
        print(f"EPUB build failed: {exc}", file=sys.stderr)
        return 1
    print(f"Built EPUB: {built}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
