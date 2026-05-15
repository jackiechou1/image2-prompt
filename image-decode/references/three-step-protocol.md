# Three-Step Protocol

Use this file for iterative work after the first decode.

## Step 1: let it decode

Input: reference image plus a short command such as “拆”.

Output:

1. classify image type
2. decode seven dimensions
3. generate copy-ready prompt
4. state uncertainties

Do not ask for a long brief when the reference image is enough.

## Step 2: swap subject, preserve skeleton

Keep these unchanged unless the user explicitly says otherwise:

- style anchor
- aspect ratio
- composition skeleton
- lighting direction
- typography placement
- material language

Change these:

- main subject
- product category
- model/person description
- headline literal
- brand-safe decorative details

Template:

```text
保持原图的 [style anchor], [composition], [lighting]. Replace the main subject with [new subject], keeping [same pose/object relation/layout]. Text: "[new literal]". [atmosphere if unchanged]. Negative prompt: [same relevant negatives].
```

## Step 3: tune atmosphere

Change only one or two axes at a time:

- color temperature: warmer, cooler, dusk, fluorescent, neon
- season: spring rain, summer noon, autumn dry air, winter blue hour
- location nouns: Guangzhou tower, hutong alley, glass office, beach kiosk
- texture nouns: linen, chrome, rice paper, acrylic, wet asphalt
- emotional noun anchors: after-work subway, holiday market, quiet museum, school corridor

Avoid vague edits like “make it more premium”. Convert them:

- premium: travertine stone, brushed aluminum, museum plinth, editorial white space
- energetic: flash snapshot, diagonal layout, sticker bursts, saturated red-orange
- calm: low contrast, linen texture, window light, muted beige and sage

## Variant output pattern

When the user requests variants, produce:

1. base prompt from the reference
2. subject-swap prompt
3. atmosphere-tuned prompt
4. compact negative prompt shared by all variants

Keep each prompt copy-ready.
