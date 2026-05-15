# Example 02: Xiaohongshu Cover Decode

## Input scenario

User uploads a Xiaohongshu cover and says: “我想做这种感觉的图，主题换成周末 city walk。”

## Output pattern

### 七维拆解

1. 风格锚：iPhone 15 Pro snapshot, 24mm wide lens, computational HDR, casual creator cover
2. 主体：年轻人手拿冰咖啡站在街角，穿浅色衬衫，轻松微笑
3. 构图：vertical 3:4 cover, face in upper third, large title block on left, sticker labels around subject
4. 光影：late afternoon window and street light, warm highlights, soft tree shadows
5. 文字：main title "周末松弛感"，subtitle "city walk 路线"
6. 氛围：plane tree shadow, iced coffee condensation, bookstore corner, slow weekend
7. 否定词：no plastic skin, no beauty filter, no warped Chinese characters, no random logo

### Subject-swap prompt

```text
iPhone 15 Pro snapshot, 24mm wide lens, computational HDR, vertical 3:4 Xiaohongshu cover layout, face or product in the upper third, large cream-white title block on the left, small sticker labels around the subject, replace the main subject with a weekend city walk flat lay: iced coffee, folded map, sunglasses, tote bag, bookstore receipt, late afternoon plane tree shadows, warm highlights, relaxed weekend mood. Text: "周末松弛感" and "city walk 路线". Negative prompt: no warped Chinese characters, no random logos, no messy layout, no over-sharpening, no watermark
```
