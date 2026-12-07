from pathlib import Path
import argparse
import pymupdf4llm


def convert_pdf(input_path: str, output_path: str | None = None) -> Path:
    pdf_path = Path(input_path).expanduser().resolve()

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Input must be a PDF: {pdf_path}")

    if output_path:
        md_path = Path(output_path).expanduser().resolve()
    else:
        md_path = pdf_path.with_suffix(".md")

    # Local conversion. No LLM/API call is used here.
    md = pymupdf4llm.to_markdown(str(pdf_path))

    md_path.write_text(md, encoding="utf-8")

    print(f"INPUT:  {pdf_path}")
    print(f"OUTPUT: {md_path}")
    print(f"CHARS:  {len(md):,}")

    return md_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert a PDF to Markdown using PyMuPDF4LLM."
    )
    parser.add_argument("input", help="Input PDF path")
    parser.add_argument(
        "-o",
        "--output",
        help="Output Markdown path. Defaults to the PDF path with .md extension.",
    )

    args = parser.parse_args()

    convert_pdf(args.input, args.output)
