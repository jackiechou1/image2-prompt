# baoyu-format-markdown Skill 分析

## 定位
用于把普通文本或 Markdown 整理成更适合阅读和发布的结构化 Markdown。

## 可产出内容
- `*-analysis.md` 内容分析文件
- `*-formatted.md` 格式化后的 Markdown
- 修正后的 frontmatter、标题、summary、description

## 解决的问题
- 原始 Markdown 可读性差，缺标题、缺摘要、层级混乱
- 中英文混排、引号、强调符号等排版细节不统一

## 技术方案
1. 先做读者视角分析，识别亮点、结构、埋藏信息和格式问题。
2. 生成标题候选、frontmatter 和摘要字段。
3. 在不改写原意的前提下，补充标题层级、列表、表格、代码标记和引用块。
4. 最后调用 `scripts/main.ts` 做中英文空格、强调和引号等 typography 修正。

## 依赖与边界
- 依赖 Bun CLI 脚本
- 本质是“格式整理”而不是“内容改写”
- 适合作为 `baoyu-markdown-to-html`、社媒发布或知识库入库前的清洗环节
