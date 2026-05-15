# baoyu-translate Skill 分析

## 定位
用于做文章和文档翻译的 skill，支持 quick、normal、refined 三档流程，并支持 glossary。

## 可产出内容
- 翻译后的目标语言文件
- 分块和中间过程文件
- 术语表合并结果
- review / polish 后的精修稿

## 解决的问题
- 直接翻译容易术语不统一、长文上下文丢失
- 不同文章场景对速度和质量的要求不同

## 技术方案
1. 先阻塞式读取 `EXTEND.md`，确认目标语言、默认模式、受众和 glossary。
2. 物化输入源并创建独立输出目录，必要时做源语言识别。
3. quick 模式直接翻；normal 模式分析后翻；refined 模式再加 review 和 polish。
4. 长文按 chunk 机制分段，并把内置术语表、自定义 glossary 和 CLI glossary 合并使用。
5. 最终输出完整译文，并保留中间产物便于复审。

## 依赖与边界
- 偏“翻译流程管理”，不只是一次性句子翻译
- 质量取决于 glossary 和 review 是否到位
- 非常适合长文、本地化和可审校的翻译任务
