# Example 04: UI Mockup Decode

## Input scenario

User uploads an app screenshot and says: “这张 UI 怎么写 prompt？”

## Output pattern

### 七维拆解

1. 风格锚：Figma mobile UI mockup, iOS glassmorphism, 8pt grid, soft gradient mesh
2. 主体：健身数据 dashboard，顶部欢迎语，中间圆形进度卡片，底部训练列表
3. 构图：9:16 phone screen, safe-area spacing, card hierarchy, tab bar at bottom
4. 光影：soft translucent cards, subtle inner shadow, cool blue-purple gradient background
5. 文字：headline "Today"，button "Start workout"，tab labels "Home" "Plan" "Profile"
6. 氛围：calm morning fitness, clean wearable-data dashboard, lightweight health app
7. 否定词：no broken layout, no unreadable microcopy, no inconsistent icons, no clipped safe area

### Copy-ready prompt

```text
Figma mobile UI mockup, iOS glassmorphism, 8pt grid, vertical 9:16 phone screen, soft blue-purple gradient mesh background, safe-area spacing, top greeting card, large circular progress card in the center, workout list cards below, bottom tab bar with simple 2px line icons, translucent rounded cards with subtle inner shadows. Text: "Today", button label "Start workout", tab labels "Home", "Plan", "Profile". calm morning fitness dashboard mood, clean wearable-data app. Negative prompt: no broken layout, no unreadable microcopy, no inconsistent icon style, no clipped safe area, no random notification badges, no watermark
```
