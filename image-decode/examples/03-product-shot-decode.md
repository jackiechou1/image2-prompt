# Example 03: Product Shot Decode

## Input scenario

User uploads a cosmetic product image and says: “复刻这个产品图，但产品换成我的香薰蜡烛。”

## Output pattern

### 七维拆解

1. 风格锚：commercial studio product photography, 100mm macro lens, large softbox, editorial e-commerce look
2. 主体：单个圆柱产品正面朝向镜头，周围有少量原料道具
3. 构图：square 1:1, centered hero product, lower-third prop cluster, clean background gradient
4. 光影：large softbox from upper left, soft contact shadow, glossy label highlight
5. 文字：product label placeholder "[品牌名]" and scent name "雪松与无花果"
6. 氛围：travertine stone, dried fig slices, cedar wood chips, calm spa shelf
7. 否定词：no deformed product geometry, no fake logo, no impossible shadow, no unreadable label

### Copy-ready prompt

```text
commercial studio product photography, 100mm macro lens, large softbox from upper left, square 1:1 e-commerce hero composition, centered cylindrical scented candle jar facing the camera, matte cream label with exact text "[品牌名]" and "雪松与无花果", lower-third prop cluster with dried fig slices and cedar wood chips, travertine stone surface, clean beige background gradient, soft contact shadow, subtle glossy highlight on glass rim, calm spa shelf atmosphere. Negative prompt: no deformed product geometry, no fake logo, no unreadable label, no random text, no impossible shadow direction, no watermark
```
