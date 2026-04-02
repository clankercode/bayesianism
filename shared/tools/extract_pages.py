"""Extract specific page ranges from PDFs into small files for agent reading."""
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter

def extract(input_path: str, output_path: str, start: int, end: int):
    """Extract pages start-end (1-indexed, inclusive) from input to output."""
    reader = PdfReader(input_path)
    writer = PdfWriter()
    for i in range(start - 1, min(end, len(reader.pages))):
        writer.add_page(reader.pages[i])
    with open(output_path, 'wb') as f:
        writer.write(f)
    print(f"  {output_path}: pages {start}-{end} ({min(end, len(reader.pages)) - start + 1} pages)")

if __name__ == '__main__':
    resources = Path(__file__).resolve().parent.parent / "resources"
    extracts = resources / "extracts"
    extracts.mkdir(exist_ok=True)

    books = {
        "Earman1992_BayesOrBust.pdf": [
            ("toc", 1, 10),
            ("ch3", 33, 62),      # Ch 3 area (partition requirement)
            ("ch6", 100, 130),    # Ch 6 area (convergence)
        ],
        "HowsonUrbach2006_ScientificReasoning3ed.pdf": [
            ("toc", 1, 12),
            ("ch3", 50, 90),      # Ch 3 area (subjective priors)
        ],
        "VanFraassen1989_LawsAndSymmetry.pdf": [
            ("toc", 1, 10),
            ("ch12", 290, 330),   # Ch 12 area (cube factory)
        ],
        "Savage1972_FoundationsOfStatistics.pdf": [
            ("toc", 1, 12),
            ("ch1-2", 13, 50),    # Foundations chapters
        ],
        "Jaynes2003_ProbabilityTheory.pdf": [
            ("toc", 1, 10),
            ("preface", 11, 25),
            ("ch11", 300, 330),   # Ch 11 area (entropy principle)
            ("ch12", 330, 360),   # Ch 12 area (ignorance priors)
        ],
    }

    for filename, ranges in books.items():
        filepath = resources / filename
        if not filepath.exists():
            print(f"SKIP: {filename} not found")
            continue
        print(f"\n{filename}:")
        for label, start, end in ranges:
            stem = filename.replace(".pdf", "")
            out = extracts / f"{stem}_{label}.pdf"
            try:
                extract(str(filepath), str(out), start, end)
            except Exception as e:
                print(f"  ERROR extracting {label}: {e}")

    print(f"\nDone. Extracts in {extracts}/")
