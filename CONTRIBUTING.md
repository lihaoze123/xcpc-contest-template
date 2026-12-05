# 协作与命题指南 / Contributing Guide

本仓库采用 **Contest-as-Code** 工作流，所有题目、测试数据配置、比赛编排与模板变更均通过 Git 分支和 Pull Request 进行协作审查。

## 目录约定

- `problems/<slug>/`：每道题独立一个目录，`slug` 创建后不再改名。
- `contests/<id>/contest.toml`：通过题目 `slug` 活引用题目；只允许覆写元数据（如 `title`、`limits`）与单题模板参数，不复制题面正文。
- `templates/`：工作区共享排版模板与 `preamble.typ`（纳入 Git）。
- `build/`、`.xcpc/`、`dist/`：本地构建与导出产物，已在 `.gitignore` 中忽略，严禁提交。

## 标准出题流程

1. **认领或提出题目**：通过 Issue 模板创建新题提案，确定 `slug` 与负责人。
2. **创建分支并编写题目**：
   ```bash
   git checkout -b feat/problem-<slug>
   xcpc package init <slug>
   ```
   编写 `problem.toml`、`statement.zh.md` / `statement.en.md`、`editorial.md`、`samples/`、`validator.cpp`、生成器以及多档解法（至少包含标程 `std`、一个独立参考解与一个预期失败解）。
3. **本地严格验题**：
   ```bash
   xcpc package build <slug> --strict
   python3 scripts/ci-verify.py --mode full
   ```
4. **提交 Pull Request**：
   - 在 PR 中勾选所有审题检查项；
   - 等待 `Contest CI` 流水线全部通过，并下载 Artifact 中的 PDF 预览核对公式与排版；
   - 由 `CODEOWNERS` 中指定的审题人（tester）完成 Code Review 后合并至 `main`。

## 冻结与正式发布

- 比赛定稿后，由组卷人在本地执行 `xcpc contest freeze <id>` 将定稿快照与 PDF 固化进 `contests/<id>/snapshot/` 并提交至 `main`。
- 推送语义化标签（如 `git tag v1.0.0 && git push origin v1.0.0`），`Release Contest Packages` 流水线会自动产出所有 PDF、DOMjudge/Hydro OJ 赛事包与校验文件并发布 GitHub Release。
