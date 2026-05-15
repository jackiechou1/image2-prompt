# baoyu-post-to-wechat Skill 分析

## 定位
用于把文章或图文内容发布到微信公众号，支持 API 和浏览器两条链路。

## 可产出内容
- 微信公众号草稿或文章
- 图文贴内容
- 本地中间 Markdown / HTML 文件
- 发布完成报告和媒体 ID

## 解决的问题
- 微信发布链路复杂，涉及封面、摘要、作者、评论设置和图片上传
- Markdown 到微信 HTML 的转换和外链兼容很容易出错

## 技术方案
1. 先加载 `EXTEND.md`，包括 theme、color、作者、评论设置和多账号信息。
2. 识别输入是 HTML、Markdown 还是纯文本，纯文本会先物化为 Markdown。
3. 选择 `api` 或 `browser` 发布方式；Markdown 输入由 skill 内部自动转换，不允许外部预转 HTML。
4. API 路径通过 `scripts/wechat-api.ts` 投递草稿；浏览器路径通过 `scripts/wechat-article.ts` 或 `wechat-browser.ts` 操作页面。
5. 对 Markdown 默认启用外链底部引用，最终返回草稿结果和本地创建文件。

## 依赖与边界
- 依赖微信 API 凭据或已登录 Chrome
- 多账号、评论开关、封面图都是关键约束
- 它负责“发布落地”，不负责写作本身
