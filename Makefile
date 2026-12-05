XCPC ?= xcpc
CONTEST ?= main

.PHONY: help verify build export list clean

help:
	@echo "Targets:"
	@echo "  make verify                  Run full strict verification and build all PDFs"
	@echo "  make build CONTEST=main      Build statement & editorial PDFs for a contest"
	@echo "  make export CONTEST=main     Export DOMjudge, Hydro, and XCPC packages"
	@echo "  make list                    List problems and contests"
	@echo "  make clean                   Remove build/ and dist/"

verify:
	python3 scripts/ci-verify.py --xcpc "$(XCPC)" --mode full --out-dir build/ci

build:
	mkdir -p build/pdfs
	$(XCPC) --system-fonts build contest "$(CONTEST)" -o "build/pdfs/$(CONTEST)-statements.pdf"
	$(XCPC) --system-fonts build contest "$(CONTEST)" --editorial -o "build/pdfs/$(CONTEST)-editorial.pdf"

export:
	mkdir -p "dist/$(CONTEST)/domjudge" "dist/$(CONTEST)/hydro"
	$(XCPC) --system-fonts export domjudge contest "$(CONTEST)" -o "dist/$(CONTEST)/domjudge"
	$(XCPC) --system-fonts export hydro contest "$(CONTEST)" -o "dist/$(CONTEST)/hydro"
	$(XCPC) --system-fonts export xcpc contest "$(CONTEST)" -o "dist/$(CONTEST).xcpc.zip"

list:
	$(XCPC) list

clean:
	rm -rf build dist
