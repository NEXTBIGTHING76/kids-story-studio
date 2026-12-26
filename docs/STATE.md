# Project state

## Current scope

This is a complete, model-agnostic starter kit, not a hosted application. It includes a two-character example cast, three linked scene prompts, reusable page templates, JSON schemas, dependency-free repository and continuity checks, an EPUB 3 builder, an ebook-creation skill, and a complete sample manuscript.

## Canonical example

- Cast: `moonlit-meadow`.
- Character IDs: `milo-fox` and `pippa-owl`.
- Canon: [`bibles/character_visual_dna.json`](../bibles/character_visual_dna.json).
- Scene prompt contract: [`schemas/scene_prompt.schema.json`](../schemas/scene_prompt.schema.json).

## Validation

From the repository root, run:

```bash
python verify_repo.py
python validators/check_continuity.py
python -m unittest discover -s tests -v
python tools/build_epub.py books/moonlit-meadow/book.json
```

The valid fixture passes continuity validation. The drifting fixture intentionally fails for missing locked anchors and a banned visual term; the unit test asserts that failure. The continuity checker defaults to `scenes/*.json`, so fixtures do not make the normal sample-scene check fail.

The EPUB builder uses Python's standard library, validates manuscript metadata and chapters, and creates a reflowable EPUB 3 archive under `exports/`. The repository also includes the built sample at `books/moonlit-meadow/the-star-in-the-meadow.epub`. The output directory is ignored by Git. The ebook skill's idea bank is trend-inspired editorial brainstorming, not a live-market ranking.

## Maintenance policy

Update the canonical bible first when intentionally changing a character. Then update its Markdown sheet, scenes, fixtures, schemas if the data shape changes, and this state note if the scope changes. Keep root instruction files as short links to [`AI_RULES.md`](AI_RULES.md).