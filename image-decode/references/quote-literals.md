# Quote Literal Rules

Use this file whenever the target image contains title text, labels, buttons, subtitles, UI copy, or brand-like typography.

## Core rule

Text that must appear in the generated image should be written exactly inside quotation marks.

Good:

- `headline text "春日上新"`
- `small red sticker text "限时"`
- `button label "立即购买"`
- `poster title "CITY WALK"`

Weak:

- `some Chinese title`
- `a promotional slogan`
- `text like the reference`

## Preserve layout

When text is part of the composition, specify:

- literal content
- position
- alignment
- size hierarchy
- font character
- relationship to image elements

Example:

`large condensed headline "周末松弛感" aligned top-left, two-line layout, cream white letters, small handwritten note "48h guide" overlapping the lower right of the title`

## Line breaks

Use line breaks when stacked type is essential:

```text
stacked headline text "春日\n上新" in two lines, centered at the top
```

## Unclear reference text

If text is visible but not readable, do not hallucinate. Use one of these:

- `unclear small caption, keep as decorative blurred microtext`
- `text placeholder "[替换为精确文案]" in the same position`
- `疑似标题 "..."，需用户确认`

## Model reliability notes

- Give fewer text elements for higher accuracy.
- Put critical text near the start of the prompt and repeat it once in a dedicated text clause.
- For UI screenshots, specify each label only where necessary; avoid dozens of tiny literal strings.
- For Chinese typography, request clean printed Chinese characters and add `no broken Chinese characters` in negatives.
