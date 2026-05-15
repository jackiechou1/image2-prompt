# baoyu-danger-gemini-web Skill 分析

## 定位
这是一个基于 Gemini Web 逆向接口的文本/图像生成后端 skill，可被其他 skill 复用，也可直接单独调用。

## 可产出内容
- 文本生成结果
- 本地图片文件
- 多轮对话 session 结果
- 参考图驱动的视觉分析或变体输出

## 解决的问题
- 某些场景下官方 API 不可用或不方便接入
- 需要一个能同时处理文本、图像和多轮上下文的 Gemini Web 后端

## 技术方案
1. 首先检查 consent 文件，确保用户接受逆向接口使用风险。
2. 再读取 `EXTEND.md` 中的默认模型、代理和数据目录设置。
3. 通过 `scripts/main.ts` 统一承接 prompt、promptfiles、reference image 和 sessionId。
4. 下层 `scripts/gemini-webapi/*` 负责与 Gemini Web 的逆向协议交互。

## 依赖与边界
- 依赖 Bun 和逆向 Gemini Web 协议
- 存在稳定性、账号和合规风险
- 更适合作为“后端能力”，不适合作为长期稳定官方接口替代
