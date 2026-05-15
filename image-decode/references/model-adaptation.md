# Model Adaptation

Use this file when the user names a target image model or when prompt wording needs to be adapted.

## GPT Image 2

Best for instruction-following, image editing, and literal text control.

Prompt tips:

- Put quote literals directly in the prompt.
- Use explicit layout instructions.
- Mention exact aspect ratio and crop.
- Keep the negative prompt concise.
- For image edits, say what must remain unchanged.

Pattern:

`Create a vertical 4:5 poster preserving the reference layout: [style], [subject], [composition], [lighting]. Text: "...". Negative prompt: ...`

## Nano Banana 2

Best for fast variants and style transfer-like reuse.

Prompt tips:

- Keep the skeleton clause short and prominent.
- Avoid too many typography elements.
- Use strong nouns for style and atmosphere.

Pattern:

`Use the reference as a style and composition guide. Keep [layout/light/color]. Replace subject with [new subject]. Text: "...". no ...`

## Seedream

Best for vivid visual rendering, posters, and design-forward images.

Prompt tips:

- Use rich material and lighting clauses.
- Put visual hierarchy and poster composition early.
- Add clean typography constraints if text matters.

Pattern:

`poster design, [medium anchor], [layout], [subject], [materials], [lighting], bold clean text "...", negative prompt: ...`

## MAI-Image

Best for balanced commercial image generation and practical prompt phrasing.

Prompt tips:

- Use natural language with concrete anchors.
- Avoid extremely long negative lists.
- Specify product geometry and brand-safe label handling.

Pattern:

`A commercial product image in [style], featuring [subject], [composition], [lighting], [atmosphere], with exact text "...". Avoid ...`

## Cross-model compact prompt

When no target model is specified, output a model-neutral prompt:

`[style anchor], [subject], [composition], [lighting], text "...", [atmosphere]. Negative prompt: [compact negatives].`
