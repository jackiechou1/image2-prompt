# Skills 整体技术方案

## 扫描范围
- 本次共分析 `23` 个 skill，来源包括：
- `resume-optimizer/SKILL.md`
- `baoyu-skills-main/skills/*/SKILL.md`
- `baoyu-skills-main/.claude/skills/release-skills/SKILL.md`

## 总体分层
1. 触发层：由 `SKILL.md` front matter 的 `name`、`description`、关键词和示例命令定义触发条件。
2. 编排层：由 `SKILL.md` 正文定义执行步骤、确认策略、输出目录、引用资料和错误处理。
3. 配置层：大量 skill 使用 `EXTEND.md`、`.baoyu-skills/.env` 或用户级配置目录做默认项覆盖。
4. 执行层：分为 5 类实现。
   - 纯工作流型：主要依赖 prompt、规则和参考文档。
   - Bun/TypeScript CLI 型：通过 `scripts/*.ts` 做实际转换、抓取、渲染或发布。
   - 图像生成后端型：调用 `imagegen`、`baoyu-imagine` 或多家图像 API。
   - 浏览器自动化型：使用 Chrome、CDP、Computer Use 或插件完成登录态发布。
   - 反向接口型：通过逆向 Web API 抓取或生成，通常带显式 consent 检查。
5. 产物层：统一落地为 markdown、html、svg、png/webp、pdf/pptx、社媒草稿、发布记录等。

## 统一执行模式
- 大多数 skill 先做配置检查：如果 `EXTEND.md` 不存在，部分 skill 会阻塞并先完成初始化。
- 然后做输入识别：区分文本、文件、URL、图片引用、Markdown、HTML 或目录。
- 接着做内容分析：把“用户意图”转换成结构化计划，例如 layout、style、provider、theme、language。
- 再进入执行器：调用本地脚本、浏览器自动化、图像模型、抓取器或纯规则改写。
- 最后输出制品：保存到约定目录，并给出报告、后续操作或发布确认。

## 主要技术路线

### 1. 规则驱动型
- 代表：`resume-optimizer`、`release-skills`
- 核心是把专家流程写进 `SKILL.md` 和 `references/`，由代理逐步执行。
- 优点是可解释性强，缺点是依赖模型严格遵守流程。

### 2. CLI 脚本型
- 代表：`baoyu-compress-image`、`baoyu-youtube-transcript`、`baoyu-markdown-to-html`
- 通过 Bun + TypeScript 提供稳定可复用的命令行执行能力。
- 适合确定性转换、下载、渲染、批处理。

### 3. 内容生成流水线型
- 代表：`baoyu-image-cards`、`baoyu-cover-image`、`baoyu-infographic`、`baoyu-slide-deck`、`baoyu-comic`
- 典型结构是“分析 -> 确认 -> 生成 outline/prompt -> 调图像后端 -> 汇总产物”。
- references 很重，说明这些 skill 本质上是“带设计系统的生成流水线”。

### 4. 发布自动化型
- 代表：`baoyu-post-to-wechat`、`baoyu-post-to-weibo`、`baoyu-post-to-x`
- 重点不是内容生成，而是把已有内容安全投递到目标平台。
- 技术关键点是登录态、浏览器控制模式、平台字段约束和最终发布确认。

### 5. 抓取与归档型
- 代表：`baoyu-url-to-markdown`、`baoyu-danger-x-to-markdown`、`baoyu-youtube-transcript`
- 技术目标是把“平台内容”转成“本地可管理资产”，方便二次加工。

## 共性设计约束
- 配置优先级清晰：CLI > frontmatter > `EXTEND.md` > `.env` > 默认值。
- 输出目录显式：很多 skill 都约定了 `prompts/`、`refs/`、`analysis.md`、`outline.md`、`cover.png` 这类文件结构。
- confirmation 明确：生成型和发布型 skill 普遍把确认步骤写成强制节点。
- 兼容多后端：尤其是图像 skill，已经把 provider 解析、限流、并发、引用图处理标准化了。
- 可组合：例如 `baoyu-format-markdown` 可以作为 `baoyu-markdown-to-html` 的预处理；`baoyu-imagine` 可作为多个视觉 skill 的底层出图器。

## 风险与边界
- `baoyu-danger-gemini-web`、`baoyu-danger-x-to-markdown` 属于反向工程接口，存在账号、稳定性和合规风险。
- 浏览器发布 skill 强依赖本机环境、Chrome 配置、剪贴板权限和登录态。
- 图像 skill 大量依赖外部模型与 API key，配置缺失时无法完成真正出图。
- 存在弃用链路：
- `baoyu-image-gen` 已被 `baoyu-imagine` 替代。
- `baoyu-xhs-images` 已被 `baoyu-image-cards` 替代。

## 推荐理解方式
- 把这些 skill 看成三层体系：
- 上层是面向用户的任务代理模板。
- 中层是具体工作流和设计规范。
- 下层是脚本、浏览器、模型 API 与本地文件系统。
- 如果后续要继续扩展，建议优先统一：
- `EXTEND.md` schema
- 输出目录命名
- prompt/analysis 文件格式
- 发布前确认与回滚策略
