# Example 05: Character Card Decode

## Input scenario

User uploads a character card and says: “复刻一下，角色换成咖啡店店员。”

## Output pattern

### 七维拆解

1. 风格锚：cel animation character card, clean ink outlines, soft gouache background, sticker-like border
2. 主体：单人半身角色，轻微侧身，手里拿杯子，表情友好
3. 构图：vertical 4:5 card, character centered, name tag at bottom, decorative icons around shoulders
4. 光影：flat cel shading, warm rim light, soft paper texture
5. 文字：name label "MIA"，role label "coffee shop crew"
6. 氛围：neighborhood cafe, latte steam, pastry tray, warm morning counter
7. 否定词：no extra fingers, no distorted face, no random logo, no unreadable text

### Subject-swap prompt

```text
cel animation character card, clean ink outlines, soft gouache background, sticker-like cream border, vertical 4:5 card layout, centered half-body character, replace the subject with a friendly coffee shop crew member wearing a canvas apron, slightly turned pose, holding a ceramic latte cup, small decorative icons of coffee beans and croissants around the shoulders, flat cel shading, warm rim light, soft paper texture, neighborhood cafe morning counter atmosphere. Text: name label "MIA", role label "coffee shop crew" at the bottom. Negative prompt: no extra fingers, no distorted face, no random logo, no unreadable text, no watermark
```
