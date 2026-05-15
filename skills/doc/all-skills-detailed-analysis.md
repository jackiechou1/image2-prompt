# Skills 全量分析与技术方案

## 文档目的

这份文档把 `C:\Users\Administrator\Desktop\image2-prompt\skills` 下扫描到的全部 `23` 个 skill 汇总到一个地方，目标不是简单复述 `description`，而是回答 5 个更关键的问题：

1. 这个 skill 本质上是做什么的。
2. 它最终能产出什么资产。
3. 它在真实工作流里解决哪一类低效问题。
4. 它背后的实现方案和依赖链条是什么。
5. 它最值得保留的“精华部分”是什么。

---

## 一页看懂这套 Skills

| Skill | 类型 | 核心产出 | 最强价值 |
|---|---|---|---|
| `resume-optimizer` | 规则工作流 | 简历诊断、改写稿、一页版简历 | 把“职责型简历”改成“结果型简历” |
| `release-skills` | 发布编排 | changelog、tag、release notes、GitHub Release | 把发布流程标准化 |
| `baoyu-diagram` | SVG 生成 | 架构图、流程图、时序图等 `.svg` | 直接把结构写成代码化图形资产 |
| `baoyu-compress-image` | 图像工具 | WebP/PNG 压缩结果 | 降低图片体积 |
| `baoyu-format-markdown` | 文本整理 | 分析稿、格式化 Markdown | 让 Markdown 变得适合阅读和发布 |
| `baoyu-markdown-to-html` | 渲染工具 | 带样式 HTML | 把 Markdown 变成平台可发布 HTML |
| `baoyu-translate` | 翻译流水线 | 译文、chunk、中间文件 | 解决长文翻译质量和术语一致性 |
| `baoyu-url-to-markdown` | 采集工具 | 网页 Markdown、本地媒体 | 把网页沉淀为本地知识资产 |
| `baoyu-danger-x-to-markdown` | 采集工具 | 推文/线程 Markdown、媒体本地化 | 保存 X 平台内容 |
| `baoyu-youtube-transcript` | 采集工具 | 字幕、SRT、元数据、封面 | 快速提取 YouTube 文本资产 |
| `baoyu-danger-gemini-web` | 逆向 AI 后端 | 文本、图片、多轮会话结果 | 给其他 skill 提供 Gemini Web 后端 |
| `baoyu-image-gen` | 图像后端 | 单图/批图结果 | 旧版多 provider 出图后端 |
| `baoyu-imagine` | 图像后端 | 单图/批图结果 | 当前主力统一出图底座 |
| `baoyu-cover-image` | 视觉生成 | 封面图、引用图说明 | 给文章生成稳定封面 |
| `baoyu-article-illustrator` | 视觉生成 | 多张文章插图、prompt、references | 自动识别文章该配什么图 |
| `baoyu-image-cards` | 视觉生成 | 社媒卡片组 | 把内容拆成适合传播的多页图卡 |
| `baoyu-xhs-images` | 视觉生成 | 小红书风格卡片组 | 旧版图卡 skill，现已被替代 |
| `baoyu-infographic` | 视觉生成 | 高密度信息图 | 一张图解释复杂内容 |
| `baoyu-slide-deck` | 视觉生成 | slide 图片、PDF、PPTX | 把内容转成演示文稿 |
| `baoyu-comic` | 视觉生成 | 多页漫画、storyboard、PDF | 把知识内容转成连贯漫画 |
| `baoyu-post-to-wechat` | 发布自动化 | 微信草稿/图文/文章 | 公众号发布链路自动化 |
| `baoyu-post-to-weibo` | 发布自动化 | 微博普通贴/头条文章草稿 | 微博发布半自动化 |
| `baoyu-post-to-x` | 发布自动化 | 推文/X Article 草稿 | 统一 X 平台发布链路 |

---

## 整体技术架构

### 1. 触发层

所有 skill 的第一入口都是 `SKILL.md` 的 front matter：

- `name`：skill 名称，决定显式调用标识。
- `description`：决定自然语言触发关键词。
- `version`：用于发布与维护。
- `metadata.openclaw.requires`：说明依赖的运行时，例如 `bun`、`npx`。

这一层的本质不是“业务实现”，而是“路由规则”。它决定什么请求该进哪个 skill。

### 2. 工作流编排层

`SKILL.md` 的正文定义真实行为，通常包含：

- Step 0 / Step 1 / Step N 的执行顺序
- 是否需要用户确认
- 输入识别方式
- 输出目录规范
- 错误处理
- 依赖的 `references/`、`prompts/`、`scripts/`

这意味着这套仓库里的很多 skill 不只是 prompt，而是“带严格操作手册的任务执行器”。

### 3. 配置层

大量 skill 共享这套配置链：

- CLI 参数
- frontmatter
- `EXTEND.md`
- `.baoyu-skills/.env`
- 用户级配置目录
- 默认值

其中 `EXTEND.md` 是这套体系最关键的设计点。它的作用不是存秘密，而是存“偏好”和“默认策略”，例如：

- 默认风格
- 默认主题
- 默认模型
- 默认发布方式
- 默认输出目录
- watermark 开关
- glossary

这使得 skill 具备“第一次问清楚，以后自动化”的能力。

### 4. 执行层

按实现方式，这套 skills 可以分成 5 类：

#### A. 纯规则工作流型

代表：

- `resume-optimizer`
- `release-skills`

特点：

- 主要依赖 `SKILL.md + references`
- 重点是专家流程、检查表和输出模板
- 可解释性高

#### B. Bun/TypeScript CLI 型

代表：

- `baoyu-compress-image`
- `baoyu-format-markdown`
- `baoyu-markdown-to-html`
- `baoyu-youtube-transcript`
- `baoyu-url-to-markdown`

特点：

- 真正执行动作的是 `scripts/*.ts`
- skill 负责输入判断、参数编排和结果解释
- 适合确定性任务和批处理

#### C. 图像生成底座型

代表：

- `baoyu-imagine`
- `baoyu-image-gen`
- `baoyu-danger-gemini-web`

特点：

- 重点是 provider 统一封装
- 负责模型、尺寸、比例、并发、引用图和重试
- 常被更上层视觉 skill 复用

#### D. 视觉生成流水线型

代表：

- `baoyu-cover-image`
- `baoyu-article-illustrator`
- `baoyu-image-cards`
- `baoyu-xhs-images`
- `baoyu-infographic`
- `baoyu-slide-deck`
- `baoyu-comic`

特点：

- 先分析内容
- 再选结构/风格/布局
- 再生成 prompt 资产
- 最后调用出图后端

#### E. 浏览器发布/逆向采集型

代表：

- `baoyu-post-to-wechat`
- `baoyu-post-to-weibo`
- `baoyu-post-to-x`
- `baoyu-danger-x-to-markdown`

特点：

- 强依赖浏览器、登录态、API 或逆向接口
- 稳定性受平台 UI 和反爬策略影响
- 通常包含确认步骤，不能完全无脑自动化

### 5. 资产输出层

这套 skill 产物不是单一格式，而是一整套内容生产资产：

- `.md`
- `.html`
- `.svg`
- `.png`
- `.webp`
- `.pdf`
- `.pptx`
- `meta.json`
- `transcript-raw.json`
- `analysis.md`
- `outline.md`
- `prompts/*.md`
- `references/*`
- 草稿、发布记录、媒体 ID

这说明它不是单点工具集，而是覆盖“采集 -> 整理 -> 生成 -> 发布”的内容生产系统。

---

## 这套 Skills 的精华部分

下面这些是整套设计里最值得保留的部分：

### 1. `EXTEND.md` 作为偏好层

这是非常成熟的设计。它把“用户喜好”和“项目默认策略”从 prompt 里抽出来，避免每次重新问一遍。

### 2. references 驱动

很多 skill 不是直接写死逻辑，而是把风格、版式、审校流程、术语、兼容规则下沉到 `references/`。这使得 skill 更容易维护和升级。

### 3. 中间产物可见

这套仓库不是“黑箱出结果”，而是愿意保留：

- `analysis.md`
- `outline.md`
- `prompts/*.md`
- `refs/*`
- `html/json/cache`

这对调试、复用和人工干预非常关键。

### 4. 上下游可组合

典型链路可以自然串起来：

- `baoyu-url-to-markdown` -> `baoyu-format-markdown` -> `baoyu-markdown-to-html` -> `baoyu-post-to-wechat`
- `baoyu-url-to-markdown` -> `baoyu-translate` -> `baoyu-cover-image` -> `baoyu-post-to-x`
- `baoyu-youtube-transcript` -> `baoyu-image-cards` / `baoyu-slide-deck` / `baoyu-comic`

### 5. 发布类 skill 都保留“最后人工确认”

这是对真实平台风险的正确处理。它们不是盲目全自动，而是默认做“半自动”。

### 6. 视觉类 skill 把“设计决策”流程化了

这不是简单调模型，而是：

- 先选内容结构
- 再选视觉风格
- 再选色板/氛围/布局
- 最后出图

这比只写一句 prompt 成熟得多。

### 7. 弃用策略清晰

- `baoyu-image-gen` -> `baoyu-imagine`
- `baoyu-xhs-images` -> `baoyu-image-cards`

这说明作者不是简单叠功能，而是在做架构收敛。

---

## 推荐的组合工作流

### 1. 网页内容沉淀链

适合把网页、推文、YouTube 内容变成本地内容资产：

- `baoyu-url-to-markdown`
- `baoyu-danger-x-to-markdown`
- `baoyu-youtube-transcript`
- `baoyu-format-markdown`

### 2. 长文发布链

适合公众号、社媒、内容站运营：

- `baoyu-format-markdown`
- `baoyu-cover-image`
- `baoyu-article-illustrator`
- `baoyu-markdown-to-html`
- `baoyu-post-to-wechat`

### 3. 知识内容视觉化链

适合课程、内容营销、知识传播：

- `baoyu-image-cards`
- `baoyu-infographic`
- `baoyu-slide-deck`
- `baoyu-comic`

### 4. 多语言内容链

适合外文资料本地化或内容出海：

- `baoyu-url-to-markdown`
- `baoyu-translate`
- `baoyu-cover-image`
- `baoyu-post-to-x`

---

## 单 Skill 详细说明

---

### 1. `resume-optimizer`

**定位**

这是一个求职材料优化 skill，重点不是礼貌给建议，而是快速识别简历里最影响面试转化率的问题。

**主要输入**

- 现有简历
- 目标岗位 JD
- 希望优化的模块或整份简历

**主要输出**

- 简历审计报告
- 关键问题清单
- 价值提炼表
- 改写后的项目经历
- 一页版简历

**解决的问题**

- 简历太像工作日报，没有成果表达
- 缺少量化信息
- 与 JD 不匹配
- 外包经历、空窗期、跳槽频率没有合理叙事

**技术方案**

- 先确认岗位、方向和优化范围。
- 用 `audit-checklist.md`、`red-flags.md` 做系统审计。
- 用 `narrative-tools.md` 把 bullet 改写成“动作 + 产物 + 结果”。
- 在明确需要时再用 `one-page-resume.md` 进行一页压缩。

**精华部分**

它最强的地方不是“润色”，而是把简历表达从职责型切到结果型，同时严格限制不编造成果。

**适用场景**

- 社招简历优化
- 校招项目描述提炼
- 投递前按 JD 定制
- 面试前自查

**边界**

- 不负责排版设计
- 不会伪造数据
- 缺信息时只能给占位符

---

### 2. `release-skills`

**定位**

通用发布编排 skill，负责版本探测、变更分析、changelog、tag 和 GitHub Release。

**主要输入**

- 当前仓库
- git 历史
- changelog 文件
- 可选 `.releaserc.yml`

**主要输出**

- 版本号更新
- 多语言 changelog
- release commit
- annotated tag
- GitHub Release

**解决的问题**

- 发版靠人工，很容易漏 changelog、tag 和 release notes
- 多语言 changelog 维护麻烦
- 多模块变更难以拆分

**技术方案**

- 自动识别 `package.json`、`pyproject.toml`、`Cargo.toml` 等版本源。
- 按 conventional commit 解析变更等级。
- 按模块拆 commit，并检查 README 是否需要同步。
- 生成多语言 changelog。
- 在确认后创建 release commit 和 tag，并可调用 `gh` 发布 release。

**精华部分**

它不是只会 bump version，而是把“发版叙事”标准化了，包括多语言 changelog 和模块拆分。

**适用场景**

- Node/Python/Rust 仓库
- 插件市场或技能仓库
- 多语言 changelog 项目

**边界**

- 依赖 git 规范和仓库整洁度
- 不替代测试流程
- 若项目非常定制化，需要 hooks 配合

---

### 3. `baoyu-diagram`

**定位**

SVG 技术图生成器，适合架构图、流程图、时序图、结构图、状态机等。

**主要输入**

- 主题描述
- 文档/文件内容
- 系统结构说明

**主要输出**

- 自包含 `.svg`

**解决的问题**

- 技术文档里的结构信息很难快速变成规范图
- 手工画图耗时且难版本化

**技术方案**

- 先判断图类型。
- 再读取对应 `references/*.md` 的布局规则。
- 使用统一暗色设计系统、字体、箭头、组件样式和间距规则。
- 输出单文件 SVG，方便直接嵌入文档或网页。

**精华部分**

它最大的价值是“图形代码化”，让图不再依赖拖拽工具，而是变成可维护资产。

**适用场景**

- 系统架构文档
- 方案汇报
- 协议流程说明

**边界**

- 不输出位图插画
- 更适合结构明确的图
- 复杂自由布局依然依赖输入质量

---

### 4. `baoyu-compress-image`

**定位**

图片压缩与格式转换工具。

**主要输入**

- 单张图片
- 图片目录
- 格式、质量、是否递归

**主要输出**

- 压缩后的 WebP 或 PNG
- 可选 JSON 结果

**解决的问题**

- 图片太大，不适合网页和社媒
- 批量优化图片很费时间

**技术方案**

- 读取 `EXTEND.md` 默认偏好。
- 调用 `scripts/main.ts` 对单图或目录递归处理。
- 支持输出路径控制和保留原图。

**精华部分**

简单，但非常实用，是所有视觉和发布 skill 的低成本前置优化器。

**适用场景**

- 发布前瘦身
- 批量转 WebP
- 社媒图片优化

**边界**

- 不做修图
- 不做风格增强

---

### 5. `baoyu-format-markdown`

**定位**

Markdown 内容整理器，偏“结构化编辑”和“排版修正”。

**主要输入**

- 原始 Markdown 或纯文本

**主要输出**

- `*-analysis.md`
- `*-formatted.md`
- frontmatter 补全结果

**解决的问题**

- 文本可读性差
- 标题和摘要缺失
- 中英文混排不自然
- 重要信息埋在长段落里

**技术方案**

- 先做内容分析。
- 再生成标题候选、slug、summary、description。
- 根据内容结构补 headings、lists、tables、quotes、code markers。
- 最后通过 CLI 做 CJK spacing、强调符号和引号清理。

**精华部分**

它的精华不是“格式化”，而是先做人类读者视角分析，再决定怎么排版。

**适用场景**

- 长文整理
- 知识库入库
- 社媒/公众号发布前清洗

**边界**

- 不负责深度内容重写
- 不是 WYSIWYG 编辑器

---

### 6. `baoyu-markdown-to-html`

**定位**

Markdown 渲染器，重点面向微信公众号等对 HTML 样式敏感的平台。

**主要输入**

- Markdown 文件
- theme、color、font、cite 等选项

**主要输出**

- `.html`
- 图片映射 JSON

**解决的问题**

- Markdown 无法直接用于平台发布
- 平台样式、外链展示、代码高亮等要求不一致

**技术方案**

- 可先建议执行 `baoyu-format-markdown`。
- 解析 `EXTEND.md` 和默认 theme。
- 按需把外链沉到底部引用。
- 调用 `scripts/main.ts` 输出带内联样式的 HTML。

**精华部分**

它不是单纯的 Markdown renderer，而是把“平台兼容样式”封装起来了。

**适用场景**

- 公众号文章准备
- 有样式要求的 HTML 导出

**边界**

- 模板化强
- 不等于网页开发框架

---

### 7. `baoyu-translate`

**定位**

文档和文章翻译流水线，支持 quick、normal、refined 三档。

**主要输入**

- 文件、URL 或文本
- 目标语言
- glossary
- audience/style

**主要输出**

- 译文
- chunk 文件
- review / polish 中间产物

**解决的问题**

- 直接翻译术语不统一
- 长文翻译上下文丢失
- 不同任务对速度和质量要求不同

**技术方案**

- 先阻塞式初始化 `EXTEND.md`。
- 物化输入并创建独立输出目录。
- quick 直接翻，normal 分析后翻，refined 加 review 和 polish。
- 通过 glossary 合并保证术语一致。

**精华部分**

这不是“翻译一句话”的工具，而是一个可审校、可复用的长文翻译生产线。

**适用场景**

- 外文长文翻译
- 本地化项目
- 术语敏感文档

**边界**

- 高质量依赖 glossary 和 review
- 对极短文本有点重

---

### 8. `baoyu-url-to-markdown`

**定位**

网页转 Markdown 的统一采集工具。

**主要输入**

- URL
- 输出路径
- 是否下载媒体
- wait mode

**主要输出**

- Markdown
- JSON
- 本地媒体目录

**解决的问题**

- 网页内容无法稳定保存到本地
- 登录态页面和复杂站点难抓

**技术方案**

- 首次运行先配置默认输出和媒体下载。
- 调用 vendored `baoyu-fetch`。
- 自动选择 adapter 或走 generic extractor。
- 需要时用浏览器等待模式人工干预后再抓。

**精华部分**

它把“网页采集 + 结构化转 Markdown + 媒体本地化”整成了一个统一入口。

**适用场景**

- 网页归档
- 内容库建设
- 文章搬运前整理

**边界**

- 受目标站点反爬限制
- 不是全文理解工具

---

### 9. `baoyu-danger-x-to-markdown`

**定位**

X/Twitter 内容归档工具。

**主要输入**

- tweet URL
- article URL
- 是否下载媒体

**主要输出**

- Markdown
- frontmatter
- 本地媒体文件

**解决的问题**

- 推文线程和媒体难保留
- 手工复制易丢上下文

**技术方案**

- 首次准备配置和 cookies。
- 调用逆向接口抓单推文、线程和文章。
- 把内容和媒体组装成 Markdown。

**精华部分**

它最有价值的是“保留线程结构和媒体”，而不是只导出文本。

**适用场景**

- 推文归档
- 素材收集
- 二次整理

**边界**

- 属于逆向接口
- 风险和稳定性都较高

---

### 10. `baoyu-youtube-transcript`

**定位**

YouTube 字幕/转录提取工具。

**主要输入**

- YouTube URL 或 video ID
- 语言、格式、章节、说话人、翻译参数

**主要输出**

- Markdown 转录稿
- SRT
- 元数据
- 原始缓存
- 封面图信息

**解决的问题**

- 视频内容难变成可搜索文本
- 多语言字幕和章节处理繁琐

**技术方案**

- 优先用 InnerTube API。
- 失败时回退到 `yt-dlp`。
- 根据参数决定时间戳、章节、翻译和输出格式。
- 缓存元数据和原始字幕，方便重复格式化。

**精华部分**

它最有价值的是“不依赖官方 API key，却能把视频内容变成可复用文本资产”。

**适用场景**

- 视频学习整理
- 课程内容沉淀
- 字幕下载

**边界**

- 受 YouTube 访问策略影响
- 不是摘要生成器

---

### 11. `baoyu-danger-gemini-web`

**定位**

Gemini Web 逆向文本/图像生成后端。

**主要输入**

- prompt
- promptfiles
- reference image
- sessionId

**主要输出**

- 文本
- 图片
- 多轮会话结果

**解决的问题**

- 当官方 Gemini API 不方便使用时，仍然需要一个 Gemini 能力入口
- 有些上层 skill 需要可视觉输入的 Gemini 后端

**技术方案**

- 先检查 consent 文件。
- 再读取 `EXTEND.md` 默认模型与代理。
- 调用 `scripts/main.ts` 统一处理文本、图像和 session。
- 下层 `gemini-webapi` 负责逆向协议细节。

**精华部分**

它的价值不在业务层，而在于“作为后端能力插槽”。

**适用场景**

- 图像后端补位
- Gemini 风格文本生成
- 多模态输入

**边界**

- 逆向接口风险高
- 稳定性不如官方 API

---

### 12. `baoyu-image-gen`

**定位**

旧版统一出图后端，已被 `baoyu-imagine` 替代。

**主要输入**

- prompt
- promptfiles
- batchfile
- ref
- provider/model

**主要输出**

- 单图或批图
- JSON 统计

**解决的问题**

- 统一接入多个图像 provider
- 支持稳定批量出图

**技术方案**

- 阻塞式初始化 `EXTEND.md`。
- CLI 层统一接收参数。
- provider 层处理模型差异、并发和引用图能力。

**精华部分**

它展示了这套仓库早期的图像后端抽象方式，是理解 `baoyu-imagine` 的前身。

**适用场景**

- 维护历史流程
- 理解旧架构

**边界**

- 已废弃
- 不建议新项目继续依赖

---

### 13. `baoyu-imagine`

**定位**

当前主力统一出图后端。

**主要输入**

- prompt / promptfiles
- batchfile
- ref
- provider/model/ar/quality

**主要输出**

- 单张图片
- 批量结果
- 重试与失败统计

**解决的问题**

- 不同模型供应商参数体系差异大
- 批量出图稳定性难控制

**技术方案**

- 用 `EXTEND.md` 统一默认 provider、quality、AR、并发。
- 通过 `main.ts` 和 `build-batch.ts` 支持单图和批图。
- provider 层封装 OpenAI、Google、OpenRouter、DashScope、Z.AI、MiniMax、Replicate 等。
- 按 provider 做限流、重试和失败汇总。

**精华部分**

它是整套视觉体系的“出图操作系统”，上层视觉 skill 的稳定性很大程度取决于它。

**适用场景**

- 单图生成
- 批量出图
- 作为其他 skill 的后端

**边界**

- 只负责后端出图，不负责高层设计决策
- 强依赖 API key 和模型供应商

---

### 14. `baoyu-cover-image`

**定位**

文章封面图生成器。

**主要输入**

- 文章内容
- 参考图片
- 五维或六维视觉偏好

**主要输出**

- `cover.png`
- 输出目录内的引用和说明文件

**解决的问题**

- 封面图风格不稳定
- 标题承载和平台传播需求难兼顾

**技术方案**

- 先分析内容。
- 再在 type、palette、rendering、text、mood 等维度做组合选择。
- 根据 quick mode 或交互确认决定是否询问用户。
- 最后生成 prompt 并调用底层出图器。

**精华部分**

它把“封面设计”从一句 prompt 提升到了参数化视觉决策。

**适用场景**

- 公众号封面
- 博客封面
- 长文头图

**边界**

- 只解决封面，不解决整篇视觉体系

---

### 15. `baoyu-article-illustrator`

**定位**

文章配图生成器。

**主要输入**

- 文章
- 参考图
- 输出偏好

**主要输出**

- 插图 outline
- 多张插图
- prompt 文件
- references

**解决的问题**

- 文章缺图，但不知道该在哪些位置配什么图
- 多图风格很难统一

**技术方案**

- 预检查配置和后端。
- 分析文章结构，识别图像机会点。
- 确认 type/style/palette 和语言。
- 按插图位生成 prompt，再调用出图器。

**精华部分**

它不是“给文章随便配图”，而是先做视觉机会分析，再做结构化生成。

**适用场景**

- 教程文
- 分析文
- 长文图解

**边界**

- 需要较清晰的文章结构
- 不是编辑器内联排版工具

---

### 16. `baoyu-image-cards`

**定位**

多页社媒卡片生成器，是当前推荐的图卡 skill。

**主要输入**

- 长文或知识点内容
- style/layout/palette 需求
- reference image

**主要输出**

- `analysis.md`
- `outline.md`
- 卡片图片序列

**解决的问题**

- 内容不适合直接发社媒
- 多页卡片缺少统一节奏与视觉一致性

**技术方案**

- 先读取 `EXTEND.md` 和默认偏好。
- 用分析框架识别受众、钩子、内容密度和节奏。
- 生成推荐方案并可做一次确认。
- 逐页生成 prompt，调用底层出图器输出卡片。

**精华部分**

它最强的点是“内容拆卡能力”，而不是单页视觉本身。

**适用场景**

- 小红书
- 微信图文卡片
- 社媒知识贴

**边界**

- 偏传播卡片，不适合正式报告

---

### 17. `baoyu-xhs-images`

**定位**

旧版小红书图片 skill，已被 `baoyu-image-cards` 替代。

**主要输入**

- 内容文本
- style/layout/palette

**主要输出**

- 多页图片卡片

**解决的问题**

- 早期用于中文平台图卡生成

**技术方案**

- 思路与 `baoyu-image-cards` 类似。
- 更强调小红书风格触发词和平台命名。

**精华部分**

它的重要性在于历史价值：说明作者从“平台专用 skill”演进到“通用图卡 skill”的方向。

**适用场景**

- 老流程兼容

**边界**

- 已废弃
- 建议迁移

---

### 18. `baoyu-infographic`

**定位**

高密度信息图生成器。

**主要输入**

- 内容文本
- layout/style 偏好
- 输出比例和语言

**主要输出**

- 主信息图
- 结构分析结果

**解决的问题**

- 一堆内容无法在一张图里讲清楚
- 纯文本可视化表达弱

**技术方案**

- 分析内容结构。
- 从大量 layout 和 style 中选最合适组合。
- 生成 publication-ready 的出图方案。
- 调用底层模型完成视觉渲染。

**精华部分**

它的亮点是“结构优先”，先决定信息骨架，再决定风格。

**适用场景**

- 总结图
- 方法图解
- 高密度知识海报

**边界**

- 如果原始内容结构很差，结果会受影响

---

### 19. `baoyu-slide-deck`

**定位**

幻灯片视觉生成器。

**主要输入**

- 内容文档
- audience
- style
- slide count

**主要输出**

- outline
- slide prompts
- slide 图片
- PDF / PPTX

**解决的问题**

- 文档不等于演讲结构
- 逐页做视觉 PPT 很耗时

**技术方案**

- 先把原始内容转换为演讲大纲。
- 再按页生成 prompt 和视觉说明。
- 调用图像后端生成 slide 图片。
- 最后合并成 PDF 或 PPTX。

**精华部分**

它不是“自动做 PPT 模板”，而是“自动做可讲述的视觉叙事 deck”。

**适用场景**

- 汇报材料
- 课程演示
- 内容分享

**边界**

- 产物首先是图片，不是完全可编辑 PPT

---

### 20. `baoyu-comic`

**定位**

知识漫画生成器。

**主要输入**

- 内容主题
- 风格、tone、preset
- reference image

**主要输出**

- storyboard
- 多页漫画
- 合并 PDF

**解决的问题**

- 教学内容难以做得生动
- 连续叙事图像的一致性难控制

**技术方案**

- 先做内容分析和风格选择。
- 再生成故事板和每页 prompt。
- 用 reference image 保持角色或视觉一致性。
- 调用后端生成每页漫画，再合并成 PDF。

**精华部分**

它真正有价值的是“叙事分镜能力”，不是单张漫画图。

**适用场景**

- 教育漫画
- 人物传记漫画
- 教程漫画

**边界**

- 依赖 prompt 和引用图管理
- 不适合严谨矢量排版场景

---

### 21. `baoyu-post-to-wechat`

**定位**

微信公众号发布自动化 skill。

**主要输入**

- Markdown / HTML / 纯文本
- cover
- theme/color
- 发布方式

**主要输出**

- 公众号草稿
- 图文贴
- 本地中间 Markdown/HTML

**解决的问题**

- 微信文章发布需要封面、摘要、作者、评论开关、内联图片等复杂设置
- Markdown 到微信文章的转换容易踩坑

**技术方案**

- 先读取 `EXTEND.md` 和多账号信息。
- 识别输入类型。
- 选 API 或 browser 路径。
- Markdown 默认内部转 HTML，并做微信友好的外链引用处理。
- 最终写入草稿箱或通过浏览器填充内容。

**精华部分**

它最精华的是“把内容准备、平台兼容和发布动作打通在一个 skill 里”。

**适用场景**

- 公众号文章发布
- 图文贴
- 多账号运营

**边界**

- 依赖账号凭据或登录态
- 平台规则变化会影响稳定性

---

### 22. `baoyu-post-to-weibo`

**定位**

微博发布自动化 skill。

**主要输入**

- 文本
- 图片/视频
- Markdown 长文

**主要输出**

- 普通微博草稿
- 微博头条文章草稿

**解决的问题**

- 微博发布需要实际浏览器交互
- 头条文章的标题、摘要和正文粘贴处理麻烦

**技术方案**

- 依赖真实 Chrome。
- 普通微博走 `weibo-post.ts`。
- 文章走 `weibo-article.ts`，自动把 Markdown 转 HTML 并替换图片占位符。
- 让用户最后人工审核并手动发布。

**精华部分**

它把微博这种强交互平台的内容投递动作标准化了。

**适用场景**

- 微博日常发文
- 微博长文投递

**边界**

- UI 变化敏感
- 需要人工最终确认

---

### 23. `baoyu-post-to-x`

**定位**

X/Twitter 发布自动化 skill，支持 Chrome 插件、Computer Use 和 CDP fallback。

**主要输入**

- 文本
- 图片/视频
- Tweet URL
- Markdown 长文

**主要输出**

- 普通推文草稿
- quote tweet 草稿
- 视频帖草稿
- X Article 草稿

**解决的问题**

- X 发布模式多，控制方式复杂
- 长文和本地图片插入流程脆弱

**技术方案**

- 先选执行模式。
- 常规发帖填文本和媒体。
- 长文先转 HTML，保留 `XIMGPH_*` 占位，再通过浏览器逐图上传替换。
- 最终在 Preview 后由用户确认发布。

**精华部分**

它的关键价值在于“明确区分 3 种浏览器控制模式”，避免错误自动化路径。

**适用场景**

- 推文运营
- X Premium 长文
- 引用评论和视频帖子

**边界**

- 强依赖平台 UI 和浏览器控制能力
- 不能无确认自动外发

---

## 选型建议

### 如果你只保留最核心的技能

优先级建议：

1. `baoyu-imagine`
2. `baoyu-format-markdown`
3. `baoyu-markdown-to-html`
4. `baoyu-url-to-markdown`
5. `baoyu-post-to-wechat`
6. `baoyu-image-cards`
7. `baoyu-cover-image`
8. `baoyu-translate`

### 如果你做内容生产

建议重点看：

- `baoyu-url-to-markdown`
- `baoyu-format-markdown`
- `baoyu-cover-image`
- `baoyu-article-illustrator`
- `baoyu-image-cards`
- `baoyu-markdown-to-html`
- `baoyu-post-to-wechat`

### 如果你做知识产品或培训材料

建议重点看：

- `baoyu-infographic`
- `baoyu-slide-deck`
- `baoyu-comic`
- `baoyu-diagram`

### 如果你做社媒运营

建议重点看：

- `baoyu-image-cards`
- `baoyu-post-to-wechat`
- `baoyu-post-to-weibo`
- `baoyu-post-to-x`

### 如果你做资料归档

建议重点看：

- `baoyu-url-to-markdown`
- `baoyu-danger-x-to-markdown`
- `baoyu-youtube-transcript`

---

## 最后的判断

这套 skills 的本质不是“很多小工具”，而是一个围绕内容生产建立的分层系统：

- 底层是运行时、API、浏览器和脚本。
- 中层是 references、preferences、analysis、prompt 资产。
- 上层是采集、整理、翻译、视觉化和发布工作流。

它真正有价值的地方有三点：

1. 把大量本来依赖人工经验的动作流程化了。
2. 把中间产物保存下来了，便于复用和审计。
3. 把“内容生产”和“平台投递”打通成了一条链。

如果后续你要继续增强这套仓库，最值得优先固化的方向是：

- 统一 `EXTEND.md` schema
- 统一 output 目录规范
- 统一 analysis / outline / prompt 文件格式
- 统一发布前确认和失败回滚策略
- 继续收敛废弃 skill，减少重复入口
