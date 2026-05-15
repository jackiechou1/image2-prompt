# baoyu-slide-deck Skill 分析

## 定位
用于把内容转成幻灯片图片序列的 skill，可进一步合成为 PDF 或 PPTX。

## 可产出内容
- 演示文稿 outline
- 每页 slide prompt
- 多页 slide 图片
- 合并后的 PDF 或 PPTX

## 解决的问题
- 文章或笔记内容无法直接拿去做演示
- 手工搭建大纲、版式和逐页视觉风格非常耗时

## 技术方案
1. 先分析内容主题、受众、页数和风格目标。
2. 生成 deck 级 outline，再拆成逐页 prompt。
3. 调用图像后端产出每页 slide 图。
4. 通过 `scripts/merge-to-pdf.ts`、`scripts/merge-to-pptx.ts` 把图片合并成可交付文稿。

## 依赖与边界
- 适合“视觉型 PPT 生成”，不等同于原生可编辑 PPT 排版系统
- 产物首先是图片，再通过脚本包装为 PDF/PPTX
- 对细粒度动画、模板母版和组件级编辑支持有限
