# release-skills Skill 分析

## 定位
用于做通用发布编排的 skill。它不绑定某一种语言或仓库，而是自动识别版本文件、变更日志和 GitHub Release 能力。

## 可产出内容
- 更新后的版本号文件
- 多语言 `CHANGELOG*.md`
- release notes 临时文件
- 分模块 commit、release commit、annotated tag
- 可选的 GitHub Release

## 解决的问题
- 手工发布流程容易漏掉版本、日志、标签和发布说明
- 多模块仓库很难把改动拆成清晰的发布单元
- 多语言 changelog 维护成本高

## 技术方案
1. 先扫描 `package.json`、`pyproject.toml`、`Cargo.toml`、`VERSION` 等文件识别项目类型。
2. 再分析 `git log`、`git diff` 和 conventional commits，判断 major/minor/patch。
3. 按 skill 或模块分组生成 changelog，并补 README 需要同步的说明。
4. 最后创建 release commit、annotated tag，并在满足条件时调用 `gh` 发布 GitHub Release。
5. 如果存在 `.releaserc.yml` hooks，则把产物准备和发布动作下沉给项目自定义脚本。

## 依赖与边界
- 依赖 `git`，可选依赖 `gh`
- 适合标准版本化项目，不负责业务代码测试本身
- 隐藏在 `.claude/skills` 下，更像仓库维护 skill，而不是终端用户功能 skill
