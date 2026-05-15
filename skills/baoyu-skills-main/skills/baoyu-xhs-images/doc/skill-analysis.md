# baoyu-xhs-images Skill 分析

## 定位
这是早期的小红书图片卡片生成 skill，现已被 `baoyu-image-cards` 取代。

## 可产出内容
- `analysis.md`
- `outline.md`
- 1 到 10 张小红书风格图片
- 配套 prompt 和配置中间件

## 解决的问题
- 需要把内容快速转成适合中文平台传播的图文卡片
- 需要预设风格、布局和色板，而不是每次从零设计

## 技术方案
1. 流程上与 `baoyu-image-cards` 类似，先分析内容，再确认 style/layout/palette。
2. 使用预置 style preset、layout 和 palette 把文本拆成多页图卡。
3. 调用底层图片生成后端完成每一页的出图。
4. 输出统一目录结构，便于继续投放或二次改图。

## 依赖与边界
- 已废弃，只适合维护历史项目
- 与 `baoyu-image-cards` 相比，命名更偏平台，不够通用
- 若继续扩展，建议迁移到 `baoyu-image-cards`
