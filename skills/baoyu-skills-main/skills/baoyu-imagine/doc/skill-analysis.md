# baoyu-imagine Skill 分析

## 定位
这是当前主推的多提供商 AI 图片生成 skill，是多个视觉内容 skill 的底层出图器。

## 可产出内容
- 单张或批量图片
- 参考图生成结果
- 批量任务 JSON / 统计信息
- 可供其他 skill 复用的批处理输入

## 解决的问题
- 给视觉生成工作流提供统一、可配置、可扩展的图片生成后端
- 降低不同 provider 模型、尺寸、比例、并发策略之间的接入复杂度

## 技术方案
1. 用 `EXTEND.md` 先固定默认 provider、model、quality、输出位置和并发策略。
2. 通过 `scripts/main.ts` 和 `scripts/build-batch.ts` 支持单图、批图、saved prompt files 三种模式。
3. provider 适配层统一处理 API 参数、长宽比、参考图能力和错误重试。
4. 对批量任务做 worker 控制、provider 级节流和失败重试，保证吞吐稳定。

## 依赖与边界
- 依赖外部 API key 和网络
- 是底层出图能力，不包含强设计语义；设计系统通常由上层 skill 提供
- 与 `baoyu-image-gen` 相比更适合作为未来扩展基础
