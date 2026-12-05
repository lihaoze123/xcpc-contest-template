#!/usr/bin/env python3
"""Contest-as-Code verification, PDF build, and Markdown summary generator.

Designed to run both locally (`python3 scripts/ci-verify.py --mode full`) and
inside GitHub Actions (`.github/workflows/ci.yml`). Uses only the Python 3
standard library.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


MARKER = "<!-- xcpc-ci-report -->"


def run_cmd(cmd: list[str], cwd: Path) -> tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        cwd=str(cwd),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


def run_xcpc_json(xcpc: str, workspace: Path, args: list[str]) -> tuple[int, dict[str, Any]]:
    cmd = [xcpc, "--system-fonts", "-w", str(workspace), *args, "--json"]
    rc, stdout, stderr = run_cmd(cmd, workspace)
    try:
        payload = json.loads(stdout)
    except json.JSONDecodeError:
        payload = {
            "ok": False,
            "error": {
                "code": "invalid_json",
                "message": (stderr or stdout or f"command exited with code {rc}").strip(),
            },
        }
    return rc, payload


def discover_problems(workspace: Path) -> list[str]:
    problems_dir = workspace / "problems"
    if not problems_dir.is_dir():
        return []
    return sorted(
        p.name
        for p in problems_dir.iterdir()
        if p.is_dir() and (p / "problem.toml").is_file()
    )


def discover_contests(workspace: Path) -> list[str]:
    contests_dir = workspace / "contests"
    if not contests_dir.is_dir():
        return []
    return sorted(
        c.name
        for c in contests_dir.iterdir()
        if c.is_dir() and (c / "contest.toml").is_file()
    )


def detect_changed_targets(
    workspace: Path, base_ref: str, all_problems: list[str]
) -> tuple[list[str], bool]:
    rc, stdout, _ = run_cmd(
        ["git", "diff", "--name-only", f"{base_ref}...HEAD"], workspace
    )
    if rc != 0:
        return all_problems, True

    changed_files = [line.strip() for line in stdout.splitlines() if line.strip()]
    if not changed_files:
        return all_problems, True

    global_prefixes = (
        "workspace.toml",
        "templates/",
        ".github/",
        "scripts/",
    )
    if any(f.startswith(global_prefixes) for f in changed_files):
        return all_problems, True

    touched_problems: set[str] = set()
    for path in changed_files:
        parts = Path(path).parts
        if len(parts) >= 2 and parts[0] == "problems" and parts[1] in all_problems:
            touched_problems.add(parts[1])

    if not touched_problems:
        return all_problems, True

    return sorted(touched_problems), False


def has_package_sources(workspace: Path, slug: str) -> bool:
    pdir = workspace / "problems" / slug
    return (
        (pdir / "validator.cpp").is_file()
        or (pdir / "checker.cpp").is_file()
        or (pdir / "solutions").is_dir()
        or (pdir / "generators").is_dir()
    )


def has_editorial(workspace: Path, contest_id: str) -> bool:
    # Check whether any problem referenced in the workspace has an editorial.md.
    for slug in discover_problems(workspace):
        if (workspace / "problems" / slug / "editorial.md").is_file():
            return True
    return False


def format_margin(report: dict[str, Any]) -> str:
    margin = report.get("safety_margin") or {}
    std_ms = margin.get("std_max_time_ms")
    limit_ms = margin.get("time_limit_ms")
    ratio = margin.get("std_time_ratio")
    if std_ms is None or limit_ms is None:
        return "—"
    pct = f"{ratio * 100:.1f}%" if isinstance(ratio, (int, float)) else "—"
    return f"{std_ms}ms / {limit_ms}ms ({pct})"


def format_solutions(report: dict[str, Any]) -> str:
    sols = report.get("solutions") or []
    if not sols:
        return "—"
    matched = sum(1 for s in sols if s.get("matched"))
    return f"{matched}/{len(sols)} matched"


def build_markdown_report(
    mode_label: str,
    package_results: list[tuple[str, int, dict[str, Any]]],
    bilingual_results: list[tuple[str, str, int, dict[str, Any]]],
    contest_results: list[tuple[str, str, int, dict[str, Any]]],
    built_pdfs: list[Path],
    all_ok: bool,
) -> str:
    status_badge = "PASS" if all_ok else "FAIL"
    lines: list[str] = [
        MARKER,
        f"## XCPC Contest-as-Code Verification — {status_badge}",
        "",
        f"> Scope: `{mode_label}`",
        "",
    ]

    if package_results:
        lines.extend(
            [
                "### Problem Packages (`--strict`)",
                "",
                "| Problem | Status | Tests | Solutions | Std Time Margin | Checker |",
                "| :--- | :---: | :---: | :---: | :---: | :---: |",
            ]
        )
        for slug, rc, payload in package_results:
            ok = rc == 0 and payload.get("verified") is True and payload.get("ok") is True
            status = "PASS" if ok else "FAIL"
            tests = len(payload.get("tests") or [])
            sols = format_solutions(payload)
            margin = format_margin(payload)
            checker = payload.get("checker") or "—"
            lines.append(
                f"| `{slug}` | {status} | {tests} | {sols} | {margin} | `{checker}` |"
            )
        lines.append("")

    if bilingual_results:
        lines.extend(
            [
                "### Bilingual Statement Checks",
                "",
                "| Problem | Language | Status | Pages | Diagnostics |",
                "| :--- | :---: | :---: | :---: | :---: |",
            ]
        )
        for slug, lang, rc, payload in bilingual_results:
            ok = rc == 0 and payload.get("ok") is True
            status = "PASS" if ok else "FAIL"
            pages = payload.get("pages", "—")
            diags = len(payload.get("diagnostics") or [])
            lines.append(f"| `{slug}` | `{lang}` | {status} | {pages} | {diags} |")
        lines.append("")

    if contest_results:
        lines.extend(
            [
                "### Contest Preflight & Typesetting",
                "",
                "| Contest | Target | Status | Pages | Compile | Diagnostics |",
                "| :--- | :---: | :---: | :---: | :---: | :---: |",
            ]
        )
        for cid, target, rc, payload in contest_results:
            ok = rc == 0 and payload.get("ok") is True
            status = "PASS" if ok else "FAIL"
            pages = payload.get("pages", "—")
            ms = payload.get("compile_ms")
            ms_str = f"{ms}ms" if ms is not None else "—"
            diags = len(payload.get("diagnostics") or [])
            lines.append(
                f"| `{cid}` | `{target}` | {status} | {pages} | {ms_str} | {diags} |"
            )
        lines.append("")

    if built_pdfs:
        lines.append("### Built PDF Artifacts")
        lines.append("")
        for pdf in built_pdfs:
            size_kb = pdf.stat().st_size / 1024.0
            lines.append(f"- `{pdf.name}` ({size_kb:.1f} KiB)")
        lines.append("")

    # Surface any errors or warnings clearly
    failures: list[str] = []
    for slug, rc, payload in package_results:
        if rc != 0 or not payload.get("verified"):
            err = (payload.get("error") or {}).get("message")
            if err:
                failures.append(f"- Package `{slug}`: {err}")
            for gate in payload.get("gates") or []:
                if gate.get("status") == "fail":
                    failures.append(
                        f"- Package `{slug}` gate `{gate.get('id')}`: {gate.get('message')}"
                    )
    for cid, target, rc, payload in contest_results:
        for diag in payload.get("diagnostics") or []:
            failures.append(
                f"- Contest `{cid}` ({target}) [{diag.get('severity', 'error')}] "
                f"`{diag.get('code', '')}`: {diag.get('message', '')}"
            )
    for slug, lang, rc, payload in bilingual_results:
        for diag in payload.get("diagnostics") or []:
            failures.append(
                f"- Problem `{slug}` ({lang}) [{diag.get('severity', 'error')}] "
                f"`{diag.get('code', '')}`: {diag.get('message', '')}"
            )

    if failures:
        lines.extend(["### Diagnostics & Failures", "", *failures, ""])

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify XCPC contest workspace.")
    parser.add_argument(
        "--workspace", default=".", help="Path to the XCPC workspace (default: .)"
    )
    parser.add_argument(
        "--xcpc", default="xcpc", help="Path to the xcpc CLI binary (default: xcpc)"
    )
    parser.add_argument(
        "--mode",
        choices=("pr", "full"),
        default="full",
        help="pr = incremental problem verification when possible; full = verify everything",
    )
    parser.add_argument(
        "--base-ref",
        default="origin/main",
        help="Git base ref for incremental PR diff detection",
    )
    parser.add_argument(
        "--out-dir",
        default="build/ci",
        help="Output directory for PDFs, JSON reports, and report.md",
    )
    args = parser.parse_args()

    workspace = Path(args.workspace).resolve()
    out_dir = Path(args.out_dir)
    if not out_dir.is_absolute():
        out_dir = workspace / out_dir
    pdf_dir = out_dir / "pdfs"
    json_dir = out_dir / "reports"
    pdf_dir.mkdir(parents=True, exist_ok=True)
    json_dir.mkdir(parents=True, exist_ok=True)

    all_problems = discover_problems(workspace)
    all_contests = discover_contests(workspace)

    if args.mode == "pr":
        target_problems, is_full = detect_changed_targets(
            workspace, args.base_ref, all_problems
        )
        mode_label = (
            f"full ({len(target_problems)} problems)"
            if is_full
            else f"incremental ({', '.join(target_problems)})"
        )
    else:
        target_problems = all_problems
        is_full = True
        mode_label = f"full ({len(target_problems)} problems)"

    all_ok = True
    package_results: list[tuple[str, int, dict[str, Any]]] = []
    bilingual_results: list[tuple[str, str, int, dict[str, Any]]] = []
    contest_results: list[tuple[str, str, int, dict[str, Any]]] = []
    built_pdfs: list[Path] = []

    # 1. Strict package build for target problems (or all problems when contest checks need verified state)
    # Note: `xcpc check contest` checks that every referenced problem has a fresh strict verification report,
    # so in a fresh CI runner we verify all problems (fast with ~/.cache/xcpc), while recording the PR scope.
    verify_list = all_problems if not is_full else target_problems
    for slug in verify_list:
        if not has_package_sources(workspace, slug):
            continue
        print(f"[verify] xcpc package build {slug} --strict", flush=True)
        rc, payload = run_xcpc_json(
            args.xcpc, workspace, ["package", "build", slug, "--strict"]
        )
        (json_dir / f"package-{slug}.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        package_results.append((slug, rc, payload))
        if rc != 0 or payload.get("verified") is not True or payload.get("ok") is not True:
            all_ok = False

    # 2. Bilingual single-problem checks
    for slug in target_problems:
        pdir = workspace / "problems" / slug
        for lang, fname in (("chinese", "statement.zh.md"), ("english", "statement.en.md")):
            if not (pdir / fname).is_file():
                continue
            print(f"[check] xcpc check problem {slug} --language {lang}", flush=True)
            rc, payload = run_xcpc_json(
                args.xcpc, workspace, ["check", "problem", slug, "--language", lang]
            )
            bilingual_results.append((slug, lang, rc, payload))
            if rc != 0 or payload.get("ok") is not True:
                all_ok = False

    # 3. Contest preflight checks & PDF builds
    for cid in all_contests:
        print(f"[check] xcpc check contest {cid}", flush=True)
        rc, payload = run_xcpc_json(args.xcpc, workspace, ["check", "contest", cid])
        (json_dir / f"contest-{cid}.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        contest_results.append((cid, "statements", rc, payload))
        if rc != 0 or payload.get("ok") is not True:
            all_ok = False

        pdf_out = pdf_dir / f"{cid}-statements.pdf"
        print(f"[build] xcpc build contest {cid} -o {pdf_out.name}", flush=True)
        brc, bpayload = run_xcpc_json(
            args.xcpc, workspace, ["build", "contest", cid, "-o", str(pdf_out)]
        )
        if brc == 0 and pdf_out.is_file():
            built_pdfs.append(pdf_out)
        else:
            all_ok = False

        if has_editorial(workspace, cid):
            print(f"[check] xcpc check contest {cid} --editorial", flush=True)
            erc, epayload = run_xcpc_json(
                args.xcpc, workspace, ["check", "contest", cid, "--editorial"]
            )
            (json_dir / f"contest-{cid}-editorial.json").write_text(
                json.dumps(epayload, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            contest_results.append((cid, "editorial", erc, epayload))
            if erc != 0 or epayload.get("ok") is not True:
                all_ok = False

            ed_pdf_out = pdf_dir / f"{cid}-editorial.pdf"
            print(
                f"[build] xcpc build contest {cid} --editorial -o {ed_pdf_out.name}",
                flush=True,
            )
            ebrc, _ = run_xcpc_json(
                args.xcpc,
                workspace,
                ["build", "contest", cid, "--editorial", "-o", str(ed_pdf_out)],
            )
            if ebrc == 0 and ed_pdf_out.is_file():
                built_pdfs.append(ed_pdf_out)
            else:
                all_ok = False

    report_md = build_markdown_report(
        mode_label,
        package_results,
        bilingual_results,
        contest_results,
        built_pdfs,
        all_ok,
    )
    report_path = out_dir / "report.md"
    report_path.write_text(report_md, encoding="utf-8")

    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as fh:
            fh.write(report_md)

    print("\n" + report_md)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
