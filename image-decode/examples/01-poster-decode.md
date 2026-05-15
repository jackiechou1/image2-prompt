# Example 01: Poster Decode

## Input scenario

User uploads a vertical event poster and says: “拆图，想做同款活动海报。”

## Output pattern

### 识别摘要

- 图像类型：海报
- 可复刻骨架：竖版 4:5，顶部大标题，中间单一主视觉，底部信息栏和小标签
- 主要风险：如原图品牌 logo 不可复刻，改成 generic logo placeholder

### 七维拆解

1. 风格锚：risograph poster, two-color overprint, coarse paper grain, slight registration offset
2. 主体：中央一个抽象花朵形状，由几何圆片拼成，边缘有轻微错位
3. 构图：vertical 4:5 poster, centered hero shape, top headline block, bottom information strip, large margins
4. 光影：flat print lighting, no realistic shadow, visible paper texture
5. 文字：headline text "周末灵感市集"，bottom text "SAT 14:00-20:00"
6. 氛围：independent zine fair, handmade paper, red ink stamp, ticket stub
7. 否定词：no photorealistic shadow, no random logos, no warped text, no unreadable typography

### Copy-ready prompt

```text
risograph poster, two-color vermilion red and warm cream overprint, coarse paper grain, slight registration offset, vertical 4:5 event poster layout, large headline text "周末灵感市集" at the top center, centered abstract flower made of simple geometric circles, bottom information strip with text "SAT 14:00-20:00", independent zine fair mood, handmade paper texture, small red ink stamp and ticket stub details, flat print lighting, clean margins. Negative prompt: no photorealistic shadow, no random logos, no warped text, no unreadable typography, no messy layout, no watermark
```
