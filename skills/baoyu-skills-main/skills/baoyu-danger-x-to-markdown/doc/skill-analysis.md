# baoyu-danger-x-to-markdown Skill 分析

## 定位
用于把 X/Twitter 的推文、线程和文章转为 Markdown 的归档 skill，底层依赖逆向工程接口。

## 可产出内容
- 带 YAML frontmatter 的 Markdown
- 本地图片/视频媒体文件
- 可选 JSON 风格的结构化结果

## 解决的问题
- 推文内容难以稳定归档和二次整理
- 线程、引用推文和媒体资源很容易在复制过程中丢失

## 技术方案
1. 先完成首次配置，准备 cookies 或相关环境信息。
2. 通过 `scripts/main.ts` 和多份子模块脚本抓取单条推文、线程和文章。
3. 用 markdown 组装器把正文、引用、媒体、元数据整理成可落库格式。
4. 可选把媒体本地化并重写 Markdown 链接。

## 依赖与边界
- 依赖逆向工程 API，稳定性和合规性是主要风险
- 对登录态和 cookies 敏感
- 强项是保存原始平台内容，不负责平台内发布
