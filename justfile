# Justfile for bayesian-inconsistencies paper builds
# Install just: pacman -S just (Arch) or cargo install just

python := ".venv/bin/python"
md_to_typst := "shared/tools/md_to_typst.py"
md_combine := "shared/tools/md_combine.py"
typ_to_md := "shared/tools/typ_to_md.py"
paper_template := "shared/templates/academic-paper.typ"

# --- Paper directories ---
cac_dir := "papers/catch-all-collapse/paper"
ei_dir := "papers/evidence-individuation/paper"
wr_dir := "papers/winner-reversal/paper"

# Default: build everything
default: all

# Build all papers (markdown + typst + PDF)
all: markdown typst pdf

# --- Combined Markdown ---

# Build all combined markdown files
markdown: markdown-cac markdown-ei markdown-wr

# Catch-All Collapse → combined markdown
markdown-cac:
    {{python}} {{md_combine}} \
        --input {{cac_dir}}/[0-9][0-9]-*.md \
        --output {{cac_dir}}/catch-all-collapse.md \
        --title "The Catch-All Collapse" \
        --subtitle "Why Bayesian Epistemology Cannot Be the Logic of Science" \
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

# Winner Reversal → markdown (converted from handwritten typst)
markdown-wr:
    {{python}} {{typ_to_md}} \
        --input {{wr_dir}}/winner-reversal.typ \
        --output {{wr_dir}}/winner-reversal.md

# --- Typst ---

# Build all typst files from markdown
typst: typst-cac typst-ei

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

# --- PDF (via typst compile) ---

# Build all PDFs
pdf: pdf-cac pdf-ei pdf-wr

# Catch-All Collapse → PDF
pdf-cac: typst-cac
    typst compile --root . {{cac_dir}}/catch-all-collapse.typ

# Evidence Individuation → PDF
pdf-ei: typst-ei
    typst compile --root . {{ei_dir}}/evidence-individuation.typ

# Winner Reversal → PDF (handwritten typst, no markdown source)
pdf-wr:
    typst compile --root . {{wr_dir}}/winner-reversal.typ

# --- Utilities ---

# Build a single paper: just paper catch-all-collapse
paper name:
    @just markdown-{{name}} typst-{{name}} pdf-{{name}}

# Clean generated files (combined .md and .typ from markdown, not handwritten .typ)
clean:
    rm -f {{cac_dir}}/catch-all-collapse.md {{cac_dir}}/catch-all-collapse.typ {{cac_dir}}/catch-all-collapse.pdf
    rm -f {{ei_dir}}/evidence-individuation.md {{ei_dir}}/evidence-individuation.typ {{ei_dir}}/evidence-individuation.pdf
    rm -f {{wr_dir}}/winner-reversal.md {{wr_dir}}/winner-reversal.pdf
