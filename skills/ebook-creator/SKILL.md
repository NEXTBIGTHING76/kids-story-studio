# Skill: create a polished children's ebook

## Purpose

Use this workflow to turn a short, original children's story into a readable, accessible, consistent, reflowable EPUB 3. Work model-agnostically: the manuscript JSON is the durable source; ChatGPT, Claude, or Gemini can help with separate drafting, editing, and illustration passes.

## Read before starting

1. Read `docs/AI_RULES.md` and, when using an existing cast, `bibles/character_visual_dna.json`.
2. Check `docs/STATE.md` and `books/moonlit-meadow/book.json` for the supported manuscript shape and a complete example.
3. Confirm the intended age range, approximate read-aloud length, language, audience, and the emotional promise of the story. Do not include identifying details about real children.

## Trend-inspired idea bank

These are creative directions that connect to durable reader interests; they are not claims about current sales, rankings, or live social-media trends. Test an idea with intended readers and caregivers before investing in a series.

- **Cozy nature mystery:** friends notice a tiny change in a garden, meadow, or night sky and solve it through observation rather than danger.
- **Big feelings, small rituals:** a childlike character names a feeling, tries a simple calming routine, and finds a kind next step without implying feelings must disappear.
- **Gentle science wonder:** explain a familiar natural event (shadows, moon phases, rainbows, seeds) through a story and one accurate, safe observation.
- **Community helpers, everyday scale:** a neighborhood team solves a low-stakes shared problem with listening, cooperation, and age-appropriate agency.
- **Low-prep interactive read-aloud:** add a repeated phrase, countable details, or a simple pause-and-notice invitation; do not require a device, purchase, or materials.
- **Story-plus-activity companion:** pair a short narrative with a matching, drawing, or observation page using the templates in `layouts/`.
- **Shared-world mini-series:** preserve a small cast, recognizable setting, and repeatable bedtime rhythm while giving each installment a distinct emotional or curiosity question.
- **Personalization without personal data:** let readers choose a fictional color, creature, or location from safe options; never ask for a child's name, school, address, photo, or other identifying information.

For a genuinely timely topic, research current sources separately, record the date and source in your editorial notes, and distinguish measured audience evidence from a creative hunch. Do not label an idea “trending” solely because an AI suggested it.

## Create the manuscript

1. Write a one-sentence promise: who the story is for, what gentle question it explores, and how the reader should feel at the end.
2. Make a beginning, a small understandable challenge, two or three attempts that reveal character, and a reassuring resolution. Avoid peril, shame, preachiness, and an overly tidy moral.
3. Draft 3–8 short chapters or page-like sections. Each should have a specific purpose, a natural read-aloud cadence, and a transition that invites the next page without manufacturing suspense.
4. Use concrete sensory details and varied but speakable sentences. Read the text aloud; remove tongue-twisters, repeated explanations, and words that are unnecessarily difficult for the stated audience.
5. Preserve canon. Use exact character IDs in the manuscript's `characters` lists. Visual anchors in prompts must follow the bible; a prose chapter does not need to repeat image-prompt anchor phrases.
6. Check representation, factual accuracy, emotional safety, originality, and rights. A generated draft is never a substitute for human editorial review.
7. Fill out the JSON shape shown in `books/moonlit-meadow/book.json`: book metadata plus an ordered `chapters` array, each with a unique lowercase-hyphen `id`, a `title`, and non-empty `paragraphs`.

## Build and inspect the EPUB

From the repository root:

```bash
python tools/build_epub.py books/moonlit-meadow/book.json
```

The output defaults to `exports/<book-id>.epub`; choose a different path with `--output path/to/book.epub`. The builder uses only the Python standard library, writes a reflowable EPUB 3 package with navigation, semantic XHTML, embedded stylesheet, and core metadata, and rejects malformed or incomplete manuscript data.

Before distribution:

- Run `python verify_repo.py` and `python -m unittest discover -s tests -v`.
- Open the EPUB in at least two independent readers or run an EPUB checker such as EPUBCheck where available.
- Check navigation, language, title/author metadata, paragraph order, punctuation, reader font resizing, dark mode, and narrow-screen reflow.
- If adding illustrations, provide meaningful alt text, compress appropriately, preserve character canon, and verify licensing and image links. The current JSON builder intentionally supports text-only manuscripts.
- Confirm that publication rights, age labeling, and any platform-specific requirements are satisfied. Do not promise print fidelity from a reflowable ebook; use the print checklist for fixed print layouts.

## Done means

- The story is complete, original, age-appropriate, and has a satisfying gentle ending.
- The manuscript validates and builds without network access or extra packages.
- The EPUB opens with readable content and working navigation in supported readers.
- Metadata and attribution are accurate, and a human has reviewed the rendered book.
