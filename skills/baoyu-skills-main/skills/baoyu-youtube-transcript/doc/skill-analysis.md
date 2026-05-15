# baoyu-youtube-transcript Skill 分析

## 定位
用于下载 YouTube 字幕、转录文本和封面图的抓取型 skill。

## 可产出内容
- Markdown 格式转录稿
- `.srt` 字幕文件
- 视频元数据缓存 `meta.json`
- 原始字幕缓存 `transcript-raw.json`
- 可选封面图和章节、说话人信息

## 解决的问题
- 手工整理 YouTube 字幕成本高
- 需要把视频内容快速转成可搜索、可翻译、可复用的文本资产

## 技术方案
1. 调用 `scripts/main.ts` 读取 URL 或 video ID。
2. 优先用 YouTube InnerTube API 拉取字幕，受阻时自动回退到 `yt-dlp`。
3. 按参数选择语言、时间戳、章节、说话人识别、翻译和输出格式。
4. 把中间数据缓存到 `youtube-transcript/` 目录，便于重复格式化。

## 依赖与边界
- 不需要官方 API key
- 依赖 YouTube 页面可访问性和 fallback 工具可用性
- 更偏采集与整理，不负责视频摘要或再创作本身
