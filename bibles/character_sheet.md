# Character visual sheet — Moonlit Meadow

Treat [`character_visual_dna.json`](character_visual_dna.json) as the exact canon. The anchors below are required phrases in every scene prompt featuring that character. The palette values are stable references, not a demand for pixel-perfect rendering.

## Style lock

Warm storybook watercolor, soft pencil outlines, rounded silhouettes, gentle moonlit colors, simple readable shapes, and no photorealism. Keep outlines and proportions stable from page to page.

## Milo (`milo-fox`)

- **Locked identity:** small childlike fox; rounded head; compact body; large fluffy tail.
- **Locked face and traits:** large dark-brown oval eyes, small triangular charcoal nose, cream muzzle, rust-orange fur, small rounded fox ears, cream-tipped tail.
- **Palette:** fur rust orange `#C96F42`; muzzle/tail tip warm cream `#F4E6C8`; eyes dark brown `#49352D`; scarf teal `#4D9B96`.
- **Default outfit:** short knitted teal scarf with one loose end and two short fringe stitches; no other clothing.
- **Required prompt anchors:** `rust-orange fur`, `cream muzzle`, `teal scarf`, `cream-tipped tail`.
- **Banned drift terms:** `blue fur`, `red cape`, `black scarf`, `pointed ears`.

## Pippa (`pippa-owl`)

- **Locked identity:** small round-bodied young owl; broad head; short wings; two feather tufts.
- **Locked face and traits:** pale heart-shaped face, large amber eyes, round plum spectacles, tiny slate beak.
- **Palette:** feathers lavender gray `#9690AE`; face/belly pale ivory `#F3EACF`; eyes amber `#D99A3C`; spectacles plum `#76516F`; satchel coral `#E88470`.
- **Default outfit/accessories:** small coral cross-body satchel with one flap and narrow strap; round plum spectacles are always present; no other clothing.
- **Required prompt anchors:** `lavender-gray feathers`, `pale heart-shaped face`, `round plum spectacles`, `coral satchel`.
- **Banned drift terms:** `blue feathers`, `gold spectacles`, `green satchel`, `long pointed beak`.

## Drift policy

Do not use banned terms to describe a locked character. For an intentional costume or transformation, state the one-scene exception explicitly and preserve the character's underlying colors, face, and silhouette. Update the JSON bible and this sheet first if a change is meant to persist.