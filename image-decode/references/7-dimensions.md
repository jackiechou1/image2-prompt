# 7 Dimensions Protocol

Use this file when a decode needs stricter judgment or when the output feels too generic.

## Fast checklist

A complete ImageDecode answer must include:

1. style anchor
2. subject
3. composition
4. lighting
5. text
6. atmosphere
7. negative prompts

The final prompt should be copy-ready, not just analytical notes.

## 01 Style anchor

Goal: define the repeatable visual engine.

Extract concrete anchors in this order:

1. photographic equipment or capture device when the image is photo-like
2. film stock, sensor look, processing, or flash behavior
3. design or print medium when the image is graphic
4. rendering engine and material system when the image is 3D
5. art-production process when it is illustration

Strong examples:

- Kodak Portra 400 film, 35mm lens, waist-level flash, slight halation
- iPhone 15 Pro back camera, 24mm equivalent, computational HDR, natural skin texture
- Leica M6, Cinestill 800T, tungsten night street glow
- risograph poster, two-color overprint, coarse paper grain
- Figma mobile UI mockup, 8pt grid, iOS glassmorphism cards
- Octane render, translucent acrylic, studio product turntable

Weak examples:

- realistic photo
- high-end style
- modern design
- cinematic feeling

Repair weak examples by adding a concrete device, film, medium, or production anchor.

## 02 Subject

Goal: identify the main thing and its state.

Capture:

- who or what the subject is
- action or pose
- expression or emotional state
- clothing, accessories, product attributes, or object relationships
- condition: fresh, worn, glossy, dusty, wet, folded, floating, partially cropped
- scale relationships between subject and environment

Use visible evidence. Do not infer private identity, brand, or exact material unless visible.

Prompt pattern:

`[subject], [action/state], [appearance/material], [relationship to secondary objects]`

## 03 Composition

Goal: preserve the skeleton before changing content.

Always decode layout before content details.

Capture:

- aspect ratio: 1:1, 3:4, 4:5, 9:16, 16:9, banner, app screenshot
- orientation: vertical, horizontal, square
- framing: close-up, medium shot, full body, flat lay, hero product, split screen
- view angle: eye-level, low angle, overhead, three-quarter, isometric, macro
- subject placement: centered, left third, bottom anchor, diagonal flow, floating stack
- hierarchy: headline first, face first, product first, CTA first
- whitespace and margins
- foreground, midground, background layering

Prompt pattern:

`vertical 4:5 cover layout, centered hero subject, large headline at top, product cluster at lower third, generous negative space, eye-level close-up`

## 04 Lighting

Goal: make the image physically reproducible.

Capture:

- light source direction: front, side, back, top, window left, ring light, on-camera flash
- hardness: hard flash, softbox, diffused window, dappled sunlight
- color temperature: warm tungsten, cool daylight, neon magenta-blue, neutral studio
- material response: glossy highlights, matte diffusion, translucent glow, metallic reflection
- shadow behavior: crisp shadow, soft contact shadow, long sunset shadow, no shadow
- post-processing: bloom, halation, grain, HDR, contrast curve

Prompt pattern:

`hard on-camera flash from lens axis, cool white highlights on glossy plastic, deep crisp shadow behind subject, slight film grain`

## 05 Text

Goal: make text controllable.

Rules:

- Put exact requested text in quotation marks.
- Preserve line breaks if the design relies on stacked typography.
- Specify location, size, alignment, weight, and relationship to subject.
- If text in the reference is unclear, write `疑似文字："..."` or `text placeholder "[替换为精确文案]"`.
- Do not promise perfect OCR or exact font identification unless visibly obvious.

Prompt pattern:

`large bold headline "周末松弛感" at the top center, small caption "city walk guide" under it, red pill-shaped label "收藏" on the lower right`

## 06 Atmosphere

Goal: turn vague mood words into concrete anchors.

Replace vague labels with nouns:

- 国潮: Guangzhou tower, vermilion seals, enamel signs, lion dance ribbon, pearl river night skyline
- 仙气: morning mist, translucent silk, water ripples, pear blossom, pale moonlight
- 高级感: travertine stone, brushed aluminum, editorial whitespace, museum plinth, champagne highlights
- 复古: expired film grain, chrome diner, paper ticket, CRT glow, faded poster ink
- 松弛感: linen sofa, late afternoon window, half-read book, iced coffee condensation, soft wrinkles

Prompt pattern:

`quiet late-spring city walk mood, plane tree shadows, iced coffee condensation, cream linen texture, soft afternoon air`

## 07 Negative prompts

Goal: prevent common failure modes.

Place all negative prompts at the end of the final prompt. Use specific negatives tied to the target image.

Common base:

`no plastic skin, no over-sharpening, no airbrushing, no extra fingers, no warped text, no unreadable typography, no messy layout, no random logos, no watermark`

Choose only relevant negatives. Do not overload a prompt with unrelated negatives.

## Completeness rubric

Score each dimension from 0 to 2:

- 0: missing or purely generic
- 1: present but vague
- 2: concrete and actionable

A good decode scores at least 12 out of 14 and has no dimension scored 0.
