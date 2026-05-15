# baoyu-markdown-to-html Skill 分析

## 定位
用于把 Markdown 转成带内联样式的 HTML，重点面向微信公众号等对 HTML 可控但 CSS 环境受限的平台。

## 可产出内容
- `.html` 文件
- 备份文件 `.bak-*`
- 标题、摘要、图片映射等 JSON 输出

## 解决的问题
- Markdown 不能直接满足平台发布样式要求
- 外链、代码高亮、公式、PlantUML 等内容缺少统一渲染

## 技术方案
1. 若检测到中文内容，可先建议用 `baoyu-format-markdown` 做预清洗。
2. 解析 `EXTEND.md` 或跨 skill 读取 `baoyu-post-to-wechat` 的默认 theme。
3. 根据是否开启 `--cite`，决定是否把普通外链沉到底部引用区。
4. 调用 `scripts/main.ts` 把 Markdown 渲染为带内联 CSS 的 HTML，并备份旧文件。
5. 通过 stdout JSON 返回 html 路径和内容图片映射。

## 依赖与边界
- 依赖 Bun CLI
- 更适合“发布前渲染”，不是所见即所得编辑器
- 主题和样式是模板式的，不是任意网页构建器
