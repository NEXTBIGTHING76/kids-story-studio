# Scene prompt template

Create one JSON object per illustrated page, following [`../schemas/scene_prompt.schema.json`](../schemas/scene_prompt.schema.json). Replace the clearly marked square-bracket input labels with story-specific content; these are form fields, not instructions to leave unresolved in a finished scene. Keep the exact anchor phrases from [`../bibles/character_visual_dna.json`](../bibles/character_visual_dna.json) in the final `prompt` for every listed character.

```json
{
  "scene_id": "[unique-page-id]",
  "title": "[short page title]",
  "page_number": 1,
  "characters": ["[canonical-character-id]"],
  "setting": "[one calm, concrete setting and time of day]",
  "visual_anchors": ["[exact locked anchor phrase]"],
  "prompt": "[style, composition, all locked anchors, action, and generous open space for later text; no rendered lettering]",
  "negative_prompt": "[character-specific banned drift terms plus unwanted style or layout details]",
  "page_format": "A4"
}
```

Before saving a finished prompt, replace every square-bracket field, use real character IDs, list every required anchor in `visual_anchors`, and repeat all of them verbatim in `prompt`. Keep the prompt self-contained so it survives a short model session.