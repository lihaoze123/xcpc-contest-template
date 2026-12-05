# Contest-as-Code local task runner (https://github.com/casey/just)
# Override the CLI binary with: just XCPC=/path/to/xcpc verify

XCPC := env("XCPC", "xcpc")

default:
    @just --list

# Run full strict verification, bilingual checks, and contest PDF builds
verify:
    python3 scripts/ci-verify.py --xcpc {{XCPC}} --mode full --out-dir build/ci

# Strict-verify a single problem package
verify-problem slug:
    {{XCPC}} --system-fonts package build {{slug}} --strict

# Build statements and editorial PDFs for a contest
build-contest id="main":
    mkdir -p build/pdfs
    {{XCPC}} --system-fonts build contest {{id}} -o build/pdfs/{{id}}-statements.pdf
    {{XCPC}} --system-fonts build contest {{id}} --editorial -o build/pdfs/{{id}}-editorial.pdf

# Export DOMjudge, Hydro, and XCPC native packages for a contest (requires strict verification)
export-contest id="main":
    mkdir -p dist/{{id}}/domjudge dist/{{id}}/hydro
    {{XCPC}} --system-fonts export domjudge contest {{id}} -o dist/{{id}}/domjudge
    {{XCPC}} --system-fonts export hydro contest {{id}} -o dist/{{id}}/hydro
    {{XCPC}} --system-fonts export xcpc contest {{id}} -o dist/{{id}}.xcpc.zip

# Run stress testing on a problem
stress slug gen args="--seed {seed}" max_iter="200":
    {{XCPC}} package stress {{slug}} --gen {{gen}} --args "{{args}}" --max-iter {{max_iter}}

# List all problems and contests in this workspace
list:
    {{XCPC}} list

# Clean local build and export outputs
clean:
    rm -rf build dist
