# baoyu-image-gen Skill 分析

## 定位
多提供商图像生成 CLI skill，已标记为废弃，建议迁移到 `baoyu-imagine`。

## 可产出内容
- 单张生成图片
- 批量图片任务结果
- 带参考图的编辑或变体图
- JSON 格式执行结果

## 解决的问题
- 不同图像模型供应商参数不统一
- 多 prompt、大批量出图时缺少稳定的统一执行入口

## 技术方案
1. 以 `EXTEND.md` 作为阻塞式初始化入口，先确定默认 provider、model、quality、AR。
2. 通过 `scripts/main.ts` 接收 prompt、promptfiles、batchfile、ref、jobs 等参数。
3. 在 provider 层封装 OpenAI、Azure、Google、OpenRouter、DashScope、Z.AI、MiniMax、Replicate 等差异。
4. 根据 CLI、EXTEND、环境变量三层优先级解析模型和并发。
5. 单图顺序执行，批量任务按 provider 限流并行。

## 依赖与边界
- 强依赖 API key 和外部模型可用性
- 已废弃，适合理解旧方案，不建议继续作为主入口扩展
- 真正的图像质量取决于 prompt 和底层模型，不只取决于 skill
