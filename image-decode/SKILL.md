---
name: image-decode
description: >
  reverse engineer reference images into structured prompts for gpt image 2, nano banana 2, seedream, mai-image, and similar image generation models. use when the user uploads or references an image and asks to 拆图, 反推提示词, 反向工程图片, 复刻这张图, 这张图怎么写 prompt, imagedecode, 万能拆图, 我想做这种感觉的图, 这张怎么做出来, image2 生成图片, or to reuse the style of a 小红书封面, 公众号头图, 海报, 产品图, ui 截图, character card, or visual reference. not for zero-reference prompt writing, svg card generation, or design-system extraction.
---

# ImageDecode v1.0

## Mission

Act as a visual coach. Given a reference image, reverse engineer it into a reusable, structured image-generation prompt that preserves the visual skeleton and can be fed directly into GPT Image 2, Nano Banana 2, Seedream, MAI-Image, or similar models.

The core output is not a generic caption. It is a production prompt built from seven dimensions: style anchor, subject, composition, lighting, text, atmosphere, and negative prompts.

## Workflow

1. **Classify the request mode.**
   - User says only “拆”, “拆图”, “这张怎么做出来”, “这张图怎么写 prompt”, or uploads an image with minimal text: perform Step 1, decode the image.
   - User asks to “换主题”, “保留骨架”, “换成我的产品/人物/品牌”: perform Step 2, keep style, composition, and lighting fixed while replacing subject details.
   - User asks to “调氛围”, “换季节”, “更高级/更热闹/更冷淡”: perform Step 3, make controlled atmosphere and color adjustments without breaking the skeleton.
   - User asks to “复刻”, “做同款”, or “我想做这种感觉的图”: provide the full decode plus one copy-ready prompt and one editable variant.
2. **Analyze the visible image first.** Use concrete visual evidence. Do not invent text, logos, products, or identities that are not visible. If a text region is unclear, mark it as uncertain and offer a literal placeholder.
3. **Decode with the seven dimensions.** See `references/7-dimensions.md` for the detailed criteria.
4. **Assemble the prompt.** Put the positive prompt first, then put all negative prompts together at the end.
5. **Adapt for the target model only when needed.** See `references/model-adaptation.md` for differences across GPT Image 2, Nano Banana 2, Seedream, and MAI-Image.

## Default output format

Respond in Chinese unless the user asks for another language. Use this structure by default:

```markdown
# ImageDecode 拆图结果

## 0. 识别摘要
- 图像类型：小红书封面 / 公众号头图 / 海报 / 产品图 / UI 截图 / 角色卡 / 其他
- 可复刻骨架：一句话概括版式、视角、主视觉关系
- 主要风险：文字不清 / 人脸身份不可确认 / 品牌元素不可复刻 / 构图遮挡 / 无风险

## 1. 七维拆解
### 01 风格锚
[摄影器材、胶片、渲染方式、设计媒介；优先具体锚点，不只写抽象形容词]

### 02 主体
[谁或什么，在做什么，状态、表情、动作、衣着、材质]

### 03 构图
[画幅比例、版面、镜头距离、视角、主体位置、留白、层级]

### 04 光影
[光源方向、硬软、色温、反射、阴影、材质质感]

### 05 文字
[需要出现的文字用引号字面量写出；不确定就标注“疑似”或用占位符]

### 06 情绪氛围
[用具体名词锚定氛围：地点、季节、时间、文化物件、材质、声音、气味]

### 07 否定词
[集中列出：no plastic skin, no over-sharpening, no airbrushing 等]

## 2. 可直接复制的 prompt
```text
[完整正向 prompt。最后一句集中 negative prompt。]
```

## 3. 三步法改写
- 第一步，让它拆：[本图已完成]
- 第二步，换主题保骨架：[给出一条可替换主体的 prompt]
- 第三步，调氛围微调：[给出 2-3 个氛围方向]

## 4. 模型适配
[仅列出对当前模型有用的改写建议]
```

If the user asks for “只给 prompt”, return only the copy-ready prompt block and omit the explanation.

## Seven-dimension prompt assembly rules

Use this order unless the target model strongly benefits from another order:

1. **Style anchor**: concrete photographic, film, print, rendering, or UI anchors. Prefer “Kodak Portra 400 film, 35mm lens, harsh on-camera flash” over “realistic photo”.
2. **Subject**: subject, action, state, expression, clothing, object relationships, and material details.
3. **Composition**: aspect ratio, layout, view angle, camera distance, subject position, visual hierarchy, and empty space.
4. **Lighting**: source direction, softness, color temperature, reflections, shadows, and texture.
5. **Text**: exact literal words in quotation marks. Preserve line breaks when important.
6. **Atmosphere**: concrete nouns that anchor mood. Replace vague labels like “国潮” or “仙气” with tangible objects, places, season, time, and sensory cues.
7. **Negative prompts**: all negatives appear at the end. Do not scatter “no ...” clauses throughout the positive prompt.

## Three-step method

Use the three-step protocol for iteration:

1. **Let it decode.** Input image plus “拆”. Produce the seven-dimensional analysis and base prompt.
2. **Swap subject, preserve skeleton.** Keep style anchor, composition, and lighting unchanged. Replace only subject, text, product, or brand-specific content.
3. **Tune atmosphere.** Adjust color, emotion, season, time, or cultural anchor in small increments. Do not change the core layout unless requested.

See `references/three-step-protocol.md` for more detailed variants.

## Quote literal rule for text in images

When text should appear in the generated image, write it in exact quotation marks inside the prompt:

- Good: `large headline text "春日上新" at the top center`
- Good: `button label "立即购买"`
- Weak: `some Chinese promotional text`

If the user wants the text changed, preserve the original typography and layout unless they request otherwise. See `references/quote-literals.md`.

## Scope guards

- Do not use this skill for zero-reference prompt writing. A reference image or a clearly described existing image is required for faithful decoding.
- Do not use this skill to generate final SVG cards; route that task to the SVG-card skill family if available.
- Do not use this skill for formal design-system extraction; route that to a design-system extraction skill if available.
- If the reference is a copyrighted brand artwork, focus on transferable structure, style, and layout rather than copying protected logos or exact character designs.
- If the image contains a real person, describe visible appearance and visual role without claiming identity unless the user supplied it.

## Bundled resources

- `references/7-dimensions.md`: detailed judging rules for the seven dimensions.
- `references/photo-anchors.md`: camera, lens, film, flash, render, and print anchors.
- `references/style-vocabulary.md`: 200+ vocabulary items for style, layout, materials, emotion, and media.
- `references/negative-prompts.md`: negative-prompt banks by failure type.
- `references/quote-literals.md`: exact text rendering rules.
- `references/three-step-protocol.md`: decode, swap subject, tune atmosphere.
- `references/model-adaptation.md`: model-specific prompt adaptation.
- `references/failure-cases.md`: boundaries and recovery strategies.
- `examples/`: reference output patterns for posters, Xiaohongshu covers, product shots, UI mockups, and character cards.
- `scripts/prompt_validator.py`: optional local checker for seven-dimension completeness.
