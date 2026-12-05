# XCPC Contest-as-Code Template

[English](./README_EN.md)

基于 [XCPC Workstation](https://github.com/lihaoze123/xcpc-workstation) 的现代化 **Contest-as-Code** 多人协作命题模板仓库。

将题面、测试数据生成器、校验器（Validator）、自定义评测器（Checker）、多档参考解与错解、比赛组卷配置以及自动化 CI/CD 流水线统一纳入 Git 管理，通过 Pull Request 完成审题、严格验题、PDF 排版预检与 OJ 赛事包自动发布。

## 仓库内容

### 示例题目（中英双语）

| 题目目录 | 名称 | 核心演示特性 |
| :--- | :--- | :--- |
| `problems/ribbon-balance/` | 丝带配平 / Ribbon Balance | 内置标准评测器（`wcmp`）、`validator.cpp` 与正反自测、`std` + `alt_sort` 独立参考解 + `wa_overflow`（32 位溢出 WA）+ `tle_quadratic`（$O(n^2)$ TLE） |
| `problems/cyclic-shift-parity/` | 间隔排列 / Parity Permutation | 构造题、自定义 `checker.cpp`（含 `OK` / `WA` 评测器自测）、多合法解验证（`std` 与 `alt_odd_first` 均判 AC） |
| `problems/beacon-network/` | 信标网络 / Beacon Network | 树上算法、矢量配图（`assets/tree-example.svg`）、单题版式参数（`sample-layout = "wide"`）、`brute_small` 小数据交叉验证（`tags = ["small"]`）+ `tle_brute` 大数据卡暴力 |

### 示例比赛（活引用组卷）

| 比赛目录 | 名称 | 语言 | 说明 |
| :--- | :--- | :---: | :--- |
| `contests/warmup/` | XCPC Contest-as-Code Warmup | `english` | 英文热身赛，活引用 `ribbon-balance` 并覆写英文标题 |
| `contests/main/` | 2026 示例程序设计竞赛 | `chinese` | 中文正式赛，活引用全部 3 道题并附带完整题解册 |

## 工程化 CI/CD 流水线

本仓库内置三条 GitHub Actions 流水线与一个可复用复合 Action（`.github/actions/setup-xcpc`）：

1. **PR 门禁与自动验题（`.github/workflows/ci.yml`）**
   - 自动检测变更范围，运行 `xcpc package build <slug> --strict`（编译、Validator/Checker 自测、全量数据校验、解法预期匹配、标程 50% 时限安全边际检查）。
   - 执行中英双语单题预检与全部比赛的题册/题解排版检查（`xcpc check`）。
   - 自动构建题册与题解 PDF 上传为 Artifact，并在 PR 中维护单条实时汇总评论（不刷屏）。
2. **Tag 自动发布（`.github/workflows/release.yml`）**
   - 推送 `v*` 标签（如 `git tag v1.0.0 && git push --tags`）时触发全量严格验题。
   - 自动构建所有比赛的题册 PDF 与题解 PDF，导出 **DOMjudge**、**Hydro OJ** 与 **XCPC 原生归档**（`.xcpc.zip`），生成 `SHA256SUMS.txt` 并发布 GitHub Release。
3. **云端对拍（`.github/workflows/stress.yml`）**
   - 在 Actions 页面手动触发 `workflow_dispatch`，指定题目、生成器与参数模板运行 `xcpc package stress`；若发现反例自动上传 `tests/stress-*.in` 作为 Artifact。

## 快速开始

### 1. 基于模板创建你的赛事仓库

点击 GitHub 页面右上角的 **Use this template** 创建新仓库，并克隆到本地：

```bash
git clone <your-repo-url>
cd <your-repo>
```

### 2. 本地验证与构建

安装 [XCPC Workstation](https://github.com/lihaoze123/xcpc-workstation/releases)（桌面端或纯无头 `xcpc` CLI）以及 C++ 编译器（`g++` 或 `clang++`）后：

```bash
# 运行完整严格验题、双语预检与 PDF 构建（与 CI 完全一致）
just verify
# 或使用 Make / 原生命令
make verify
python3 scripts/ci-verify.py --mode full

# 单独严格验题
xcpc package build ribbon-balance --strict

# 生成正式赛题册与题解 PDF
just build-contest main

# 导出 DOMjudge、Hydro 与 XCPC 原生赛事包
just export-contest main
```

也可以直接用 **XCPC Workstation 桌面端** 打开本仓库目录，获得实时 PDF 预览、出题测试矩阵与组卷管理界面。

### 3. 协作与 AI Agent 支持

- **分工治理**：参考 `.github/CODEOWNERS` 按 `problems/<slug>/` 分配出题人与审题人，通过 `.github/PULL_REQUEST_TEMPLATE.md` 统一审题清单，详细流程见 [CONTRIBUTING.md](./CONTRIBUTING.md)。
- **AI Agent 协同**：仓库自带 `AGENTS.md` 与 `.agents/skills/xcpc-problem-creator/` 出题指南，支持通过 `xcpc mcp` 让支持 MCP 的 Agent 直接协助编写题面、生成器、Validator 与对拍验题。

## 许可证

本模板仓库以 [MIT License](./LICENSE) 开源，你可以自由复制并修改为任意赛事的私有或公开命题仓库。
