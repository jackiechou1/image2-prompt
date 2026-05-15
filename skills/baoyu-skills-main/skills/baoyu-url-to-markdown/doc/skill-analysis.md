# baoyu-url-to-markdown Skill 分析

## 定位
用于把任意网页抓取并转换为 Markdown 的采集型 skill，底层是 vendored `baoyu-fetch` CLI。

## 可产出内容
- Markdown 文件
- JSON 抓取结果
- 可选下载的 `imgs/`、`videos/` 媒体目录

## 解决的问题
- 网页内容不方便沉淀到本地知识库
- 登录态页面、验证码页面、平台型页面抓取稳定性差

## 技术方案
1. 首次运行先通过 `EXTEND.md` 确认默认输出目录和是否下载媒体。
2. 调用 `scripts/baoyu-fetch`，按 URL 自动选择 adapter。
3. 对 X、YouTube、Hacker News 等站点走专用适配器，其余页面走通用提取链路。
4. 对需要登录或手工干预的页面使用 wait mode，等页面稳定后再转 Markdown。
5. 最终根据域名和 slug 生成输出路径。

## 依赖与边界
- 依赖 Bun 和本地浏览器/CDP 能力
- 支持媒体本地化，但抓取质量仍受目标站点 DOM 和反爬策略影响
- 是“采集落库”工具，不负责深度清洗或发布排版
