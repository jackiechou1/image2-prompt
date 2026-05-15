# Failure Cases and Recovery

Use this file when the image cannot be decoded cleanly or the request is outside the skill scope.

## No reference image provided

If the user asks “拆图” but provides no image, ask for the reference image. Optionally provide the required upload instruction in one sentence.

Do not fabricate a decode.

## Text is unreadable

Do not hallucinate exact text. Use one of:

- `unclear decorative microtext`
- `text placeholder "[替换为精确文案]"`
- `疑似文字 "..."，请确认`

## Multiple images

If multiple references are uploaded:

1. identify common skeleton across images
2. list unique details by image
3. produce one merged prompt only if the user asks for fusion
4. otherwise produce separate prompts

## Protected logos and exact brand mimicry

Do not instruct copying a protected logo or exact branded character. Decode transferable structure:

- color blocking
- layout hierarchy
- material finish
- lighting
- product angle
- typography placement

Use `brand-safe label area` or `generic logo placeholder` when needed.

## Real people

Describe visible features, pose, wardrobe, and lighting. Do not infer identity, age beyond broad visible range, private attributes, or biography.

## Abstract art or low-information image

When the reference has few concrete objects, anchor the prompt on:

- medium
- palette
- stroke or texture
- composition geometry
- contrast and rhythm
- negative space

## UI screenshots

For UI images, prioritize:

- device frame and aspect ratio
- grid system and spacing
- hierarchy of screens/cards/buttons
- typography sizes and labels
- icon style
- color tokens

Do not over-specify every tiny label unless necessary.

## Overloaded prompts

If the final prompt becomes too long:

1. preserve style anchor, composition, subject, and text
2. shorten atmosphere
3. use compact negatives
4. move optional details to a variant note
