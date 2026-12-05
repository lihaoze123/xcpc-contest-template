# XCPC Contest-as-Code Template

[简体中文](./README.md)

A modern **Contest-as-Code** collaborative problem-setting template repository powered by [XCPC Workstation](https://github.com/lihaoze123/xcpc-workstation).

Keep problem statements, test generators, validators, custom checkers, reference/wrong solutions, contest compositions, and automated CI/CD pipelines in one Git repository. Every Pull Request runs strict verification, bilingual preflight checks, and PDF typesetting automatically.

## What's Inside

### Example Problems (Bilingual ZH / EN)

| Directory | Title | Highlighted Features |
| :--- | :--- | :--- |
| `problems/ribbon-balance/` | Ribbon Balance | Built-in standard checker (`wcmp`), `validator.cpp` with valid/invalid self-tests, `std` + `alt_sort` + `wa_overflow` (32-bit overflow WA) + `tle_quadratic` ($O(n^2)$ TLE) |
| `problems/cyclic-shift-parity/` | Parity Permutation | Constructive problem with custom `checker.cpp` (including `OK`/`WA` checker self-tests) and multiple accepted constructions (`std` & `alt_odd_first`) |
| `problems/beacon-network/` | Beacon Network | Tree diameter problem with vector figure (`assets/tree-example.svg`), per-problem layout option (`sample-layout = "wide"`), small-data brute-force cross-check (`tags = ["small"]`), and full-suite TLE verification |

### Example Contests (Live References)

| Directory | Name | Language | Notes |
| :--- | :--- | :---: | :--- |
| `contests/warmup/` | XCPC Contest-as-Code Warmup | `english` | English warmup contest referencing `ribbon-balance` with a title override |
| `contests/main/` | 2026 示例程序设计竞赛 | `chinese` | Chinese main contest referencing all 3 problems plus full editorial booklet |

## CI/CD Workflows

This repository ships a reusable composite action (`.github/actions/setup-xcpc`) and three GitHub Actions workflows:

1. **PR Gate & Verification (`.github/workflows/ci.yml`)**
   - Detects changed files and runs `xcpc package build <slug> --strict` (compilation, validator/checker self-tests, full test validation, solution verdict matching, and 50% time-limit safety margin).
   - Runs bilingual single-problem checks and contest preflight checks (`xcpc check`).
   - Builds statement and editorial PDFs as downloadable artifacts and maintains a single sticky summary comment on every PR.
2. **Automated Release (`.github/workflows/release.yml`)**
   - Triggered on `v*` tags (e.g. `v1.0.0`).
   - Runs full strict verification, builds all PDFs, exports **DOMjudge**, **Hydro OJ**, and **XCPC native** (`.xcpc.zip`) packages, computes `SHA256SUMS.txt`, and publishes a GitHub Release.
3. **On-Demand Stress Testing (`.github/workflows/stress.yml`)**
   - Triggered via `workflow_dispatch` with custom problem, generator, args template, and iteration budget; uploads any discovered counterexamples (`tests/stress-*.in`) as artifacts.

## Quick Start

1. Click **Use this template** on GitHub to create your own contest repository and clone it locally.
2. Install the headless `xcpc` CLI (or desktop app) from [XCPC Workstation Releases](https://github.com/lihaoze123/xcpc-workstation/releases) and ensure `g++` or `clang++` is available.
3. Run verification and builds locally:

```bash
# Full strict verification, bilingual checks, and PDF builds (matches CI)
just verify
# or
make verify

# Verify a single problem strictly
xcpc package build ribbon-balance --strict

# Export DOMjudge, Hydro, and XCPC archives
just export-contest main
```

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the multi-author workflow and `AGENTS.md` for AI Agent / MCP collaboration guidelines.

## License

Licensed under the [MIT License](./LICENSE).
