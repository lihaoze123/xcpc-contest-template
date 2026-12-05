## 变更说明 / Summary

- 涉及题目或比赛（Problem / Contest ID）：
- 变更类型：`[ ] 新题` / `[ ] 数据与验题` / `[ ] 题面或翻译` / `[ ] 组卷或模板` / `[ ] CI / 工具链`

## 出题与审题检查清单 / Checklist

- [ ] 本地或 CI 已通过 `xcpc package build <slug> --strict`（含 `validator` / `checker` 自测与全解法校验）
- [ ] 标程最慢耗时不超过时限的 50%，并包含至少一个独立参考解与至少一个预期失败解（WA / TLE）
- [ ] 中英文题面（`statement.zh.md` / `statement.en.md`）约束、公式与样例解释保持一致
- [ ] `editorial.md` 思路完整且复杂度分析准确
- [ ] 样例与手写数据均为 UTF-8（无 BOM）+ LF 换行，无多余尾随空行
- [ ] `xcpc check contest <id>` 零报错，且已目检生成的 PDF 排版
