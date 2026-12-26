# Shared AI rules

These rules apply to every model and every contributor. Keep this file authoritative; root instruction files link here rather than duplicating rules.

## Canon and continuity

- Read `bibles/character_visual_dna.json` before drafting or revising any visual prompt. Preserve every character ID, locked visual trait, palette, default outfit, and the named style unless the owner deliberately changes the bible.
- In each scene, name characters by their exact IDs and include every `anchor_keywords` phrase for each character in the prompt text. Do not replace locked phrases with loose synonyms.
- Treat `banned_drift_terms` as exclusions for the corresponding character. A requested alternate outfit or transformation must be explicitly scoped to that scene and must not silently become the new default.
- Keep neighboring pages consistent in time, place, props, and outfit. Do not add unlisted companions or alter age, species, body shape, facial features, colors, or accessories.
- Use the scene template and schema as the prompt contract. Validate JSON scenes with `python validators/check_continuity.py`.

## Story and page quality

- Write gentle, reassuring bedtime material for children. Use clear, read-aloud-friendly language, a safe emotional resolution, and age-appropriate themes. Never create graphic, sexual, hateful, or dangerous content involving children.
- Make activity directions understandable without requiring a device, purchase, or unsafe materials. Offer accessible ways to participate and avoid assumptions about a child's family, ability, or resources.
- Keep coloring art printable: bold, closed, uncluttered shapes; no gray shading, tiny detail, or essential text inside trim/bleed areas. Follow `layouts/PRINT_CHECKLIST.md`.
- Separate story text from image direction. Do not ask an image model to render long text or rely on generated lettering; leave clear space for later typesetting.
- For ebooks, preserve reading order, meaningful navigation, accurate metadata, and reflowable text; review the built EPUB in reader software before sharing.
- Treat trend suggestions as brainstorms, not verified audience or sales data. Cite dated evidence when making a claim about current popularity.

## Model workflow and privacy

- The repository is model-agnostic. Transfer only the brief, relevant character entries, and current scene between short free-tier sessions; preserve the files as the durable source of truth.
- Treat generated text and images as drafts requiring human review for continuity, age suitability, factual claims, legibility, and rights.
- Do not place names, contact details, school/location information, photographs, or other identifying information about real children into prompts, fixtures, or examples.
- Do not request or store API keys, access tokens, or credentials in tracked files. Use local environment variables only when a future integration explicitly requires them.
- When a request conflicts with these rules or the locked bible, explain the conflict and ask for an intentional canon change rather than silently drifting.