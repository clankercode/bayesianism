# Justfile for bayesian-inconsistencies paper builds
# Install just: pacman -S just (Arch) or cargo install just

python := ".venv/bin/python"
md_to_typst := "shared/tools/md_to_typst.py"
md_combine := "shared/tools/md_combine.py"
typ_to_md := "shared/tools/typ_to_md.py"
paper_template := "shared/templates/academic-paper.typ"

# --- Paper directories ---
cac_dir := "papers/catch-all-collapse/paper"
ci_dir := "papers/computational-incoherence/paper"
ct_dir := "papers/compounding-theorem/paper"
ei_dir := "papers/evidence-individuation/paper"
is_dir := "papers/ibe-smuggling/paper"
wr_dir := "papers/winner-reversal/paper"

# Default: build everything
default: all

# Build all papers (markdown + typst + PDF + HTML)
all: markdown typst pdf html

# --- Combined Markdown ---

# Build all combined markdown files
markdown: markdown-cac markdown-ci markdown-ct markdown-ei markdown-is markdown-wr

# Catch-All Collapse → combined markdown
markdown-cac:
    {{python}} {{md_combine}} \
        --input {{cac_dir}}/[0-9][0-9]-*.md \
        --output {{cac_dir}}/catch-all-collapse.md \
        --title "The Catch-All Collapse" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Computational Incoherence → combined markdown
markdown-ci:
    {{python}} {{md_combine}} \
        --input {{ci_dir}}/[0-9][0-9]-*.md \
        --output {{ci_dir}}/computational-incoherence.md \
        --title "Computational Incoherence" \
        --subtitle "The Impossibility of Tractable Bayesian Epistemology" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Evidence Individuation → combined markdown
markdown-ei:
    {{python}} {{md_combine}} \
        --input {{ei_dir}}/[0-9][0-9]-*.md \
        --output {{ei_dir}}/evidence-individuation.md \
        --title "The Evidence Individuation Problem" \
        --subtitle "A Structural Objection to Self-Sufficient Bayesian Epistemology" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Compounding Theorem → combined markdown
markdown-ct:
    {{python}} {{md_combine}} \
        --input {{ct_dir}}/[0-9][0-9]-*.md \
        --output {{ct_dir}}/compounding-theorem.md \
        --title "The Compounding Problem: How Bayesian Structural Gaps Multiply" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# IBE Smuggling → combined markdown
markdown-is:
    {{python}} {{md_combine}} \
        --input {{is_dir}}/[0-9][0-9]-*.md \
        --output {{is_dir}}/ibe-smuggling.md \
        --title "The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Winner Reversal → markdown (converted from handwritten typst)
markdown-wr:
    {{python}} {{typ_to_md}} \
        --input {{wr_dir}}/winner-reversal.typ \
        --output {{wr_dir}}/winner-reversal.md

# --- Typst ---

# Build all typst files from markdown
typst: typst-cac typst-ci typst-ct typst-ei typst-is

# Catch-All Collapse → typst
typst-cac:
    {{python}} {{md_to_typst}} \
        --input {{cac_dir}}/[0-9][0-9]-*.md \
        --output {{cac_dir}}/catch-all-collapse.typ \
        --template {{paper_template}} \
        --title "The Catch-All Collapse" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Computational Incoherence → typst
typst-ci:
    {{python}} {{md_to_typst}} \
        --input {{ci_dir}}/[0-9][0-9]-*.md \
        --output {{ci_dir}}/computational-incoherence.typ \
        --template {{paper_template}} \
        --title "Computational Incoherence" \
        --subtitle "The Impossibility of Tractable Bayesian Epistemology" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Evidence Individuation → typst
typst-ei:
    {{python}} {{md_to_typst}} \
        --input {{ei_dir}}/[0-9][0-9]-*.md \
        --output {{ei_dir}}/evidence-individuation.typ \
        --template {{paper_template}} \
        --title "The Evidence Individuation Problem" \
        --subtitle "A Structural Objection to Self-Sufficient Bayesian Epistemology" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# Compounding Theorem → typst
typst-ct:
    {{python}} {{md_to_typst}} \
        --input {{ct_dir}}/[0-9][0-9]-*.md \
        --output {{ct_dir}}/compounding-theorem.typ \
        --template {{paper_template}} \
        --title "The Compounding Problem: How Bayesian Structural Gaps Multiply" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# IBE Smuggling → typst
typst-is:
    {{python}} {{md_to_typst}} \
        --input {{is_dir}}/[0-9][0-9]-*.md \
        --output {{is_dir}}/ibe-smuggling.typ \
        --template {{paper_template}} \
        --title "The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
        --author "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)" \
        --date "2026"

# --- PDF (via typst compile) ---

# Build all PDFs
pdf: pdf-cac pdf-ci pdf-ct pdf-ei pdf-is pdf-wr

# Catch-All Collapse → PDF
pdf-cac: typst-cac
    typst compile --root . {{cac_dir}}/catch-all-collapse.typ

# Computational Incoherence → PDF
pdf-ci: typst-ci
    typst compile --root . {{ci_dir}}/computational-incoherence.typ

# Evidence Individuation → PDF
pdf-ei: typst-ei
    typst compile --root . {{ei_dir}}/evidence-individuation.typ

# Compounding Theorem → PDF
pdf-ct: typst-ct
    typst compile --root . {{ct_dir}}/compounding-theorem.typ

# IBE Smuggling → PDF
pdf-is: typst-is
    typst compile --root . {{is_dir}}/ibe-smuggling.typ

# Winner Reversal → PDF (handwritten typst, no markdown source)
pdf-wr:
    typst compile --root . {{wr_dir}}/winner-reversal.typ

# --- HTML (via typst compile) ---

# Build all HTML files
html: html-cac html-ci html-ct html-ei html-is html-wr
    @just copy-built-html

# Catch-All Collapse → HTML
html-cac: typst-cac
    typst compile --root . --features html {{cac_dir}}/catch-all-collapse.typ {{cac_dir}}/catch-all-collapse.html

# Computational Incoherence → HTML
html-ci: typst-ci
    typst compile --root . --features html {{ci_dir}}/computational-incoherence.typ {{ci_dir}}/computational-incoherence.html

# Evidence Individuation → HTML
html-ei: typst-ei
    typst compile --root . --features html {{ei_dir}}/evidence-individuation.typ {{ei_dir}}/evidence-individuation.html

# Compounding Theorem → HTML
html-ct: typst-ct
    typst compile --root . --features html {{ct_dir}}/compounding-theorem.typ {{ct_dir}}/compounding-theorem.html

# IBE Smuggling → HTML
html-is: typst-is
    typst compile --root . --features html {{is_dir}}/ibe-smuggling.typ {{is_dir}}/ibe-smuggling.html

# Winner Reversal → HTML (handwritten typst, no markdown source)
html-wr:
    typst compile --root . --features html {{wr_dir}}/winner-reversal.typ {{wr_dir}}/winner-reversal.html

# --- Utilities ---

# Build a single paper: just paper catch-all-collapse
paper name:
    @just markdown-{{name}} typst-{{name}} pdf-{{name}}

# Copy built paper PDFs to ./output
copy-built-pdfs:
    #!/usr/bin/env bash
    set -euo pipefail
    shopt -s globstar nullglob
    mkdir -p output
    pdfs=(papers/**/paper/*.pdf)
    if ((${#pdfs[@]} == 0)); then
      echo "No PDFs found matching papers/**/paper/*.pdf"
      exit 0
    fi
    cp -v "${pdfs[@]}" output/

# Copy built paper HTML files to ./output
copy-built-html:
    #!/usr/bin/env bash
    set -euo pipefail
    shopt -s globstar nullglob
    mkdir -p output
    htmls=(papers/**/paper/*.html)
    if ((${#htmls[@]} == 0)); then
      echo "No HTML files found matching papers/**/paper/*.html"
      exit 0
    fi
    cp -v "${htmls[@]}" output/

# Clean generated files (combined .md and .typ from markdown, not handwritten .typ)
clean:
    rm -f {{cac_dir}}/catch-all-collapse.md {{cac_dir}}/catch-all-collapse.typ {{cac_dir}}/catch-all-collapse.pdf {{cac_dir}}/catch-all-collapse.bib
    rm -f {{ci_dir}}/computational-incoherence.md {{ci_dir}}/computational-incoherence.typ {{ci_dir}}/computational-incoherence.pdf {{ci_dir}}/computational-incoherence.bib
    rm -f {{ct_dir}}/compounding-theorem.md {{ct_dir}}/compounding-theorem.typ {{ct_dir}}/compounding-theorem.pdf {{ct_dir}}/compounding-theorem.bib
    rm -f {{ei_dir}}/evidence-individuation.md {{ei_dir}}/evidence-individuation.typ {{ei_dir}}/evidence-individuation.pdf {{ei_dir}}/evidence-individuation.bib
    rm -f {{is_dir}}/ibe-smuggling.md {{is_dir}}/ibe-smuggling.typ {{is_dir}}/ibe-smuggling.pdf {{is_dir}}/ibe-smuggling.bib
    rm -f {{wr_dir}}/winner-reversal.md {{wr_dir}}/winner-reversal.pdf
    rm -f {{cac_dir}}/catch-all-collapse.html
    rm -f {{ci_dir}}/computational-incoherence.html
    rm -f {{ct_dir}}/compounding-theorem.html
    rm -f {{ei_dir}}/evidence-individuation.html
    rm -f {{is_dir}}/ibe-smuggling.html
    rm -f {{wr_dir}}/winner-reversal.html

# --- Site ---

# Copy built papers to site static directory
copy-papers-to-site:
    cp output/*.pdf site/static/papers/ 2>/dev/null || true
    cp output/*.html site/static/papers/ 2>/dev/null || true

# Build the site
site: copy-papers-to-site
    cd site && zola build

# Serve the site locally for development
serve-site: copy-papers-to-site
    cd site && zola serve

# --- Debate Maps ---

# Check a debate map for consistency
check-debate-map path="":
    {{python}} tools/check_debate_map.py {{path}}

# Render a debate map to Mermaid + HTML
render-debate-map path="" output="":
    {{python}} tools/render_debate_map.py {{path}} --output {{output}} --html
