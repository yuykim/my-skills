---
name: pdf-to-markdown
description: Convert PDF documents to local Markdown using PyMuPDF4LLM before reading them with an LLM. Use when a PDF needs to be searched, summarized, analyzed, classified, or inspected efficiently.
---

# PDF to Markdown

Use this skill when working with PDF documents.

The goal is to avoid sending an entire PDF directly into model context when local extraction is sufficient.

## Core rule

For long or information-dense PDFs:

1. Do not read the entire PDF directly first.
2. Convert the PDF locally to Markdown using `convert_pdf.py`.
3. Search or inspect the generated Markdown.
4. Read only the sections relevant to the current task.
5. Avoid having multiple agents independently parse the same PDF.

## Conversion

The conversion script is located in this skill directory:

`convert_pdf.py`

Run:

```powershell
python "<skill-directory>\convert_pdf.py" "<input.pdf>"
```

By default this creates:

`<input>.md`

next to the original PDF.

A custom output path may be supplied:

```powershell
python "<skill-directory>\convert_pdf.py" "<input.pdf>" -o "<output.md>"
```

## Safety rules

- Never modify or delete the original PDF.
- Never overwrite unrelated files.
- If the target Markdown file already exists and may contain user edits, ask before overwriting it.
- Do not upload the document to an external service.
- Prefer local processing.
- Do not install additional packages without user approval.
- Do not use OCR or expensive vision processing unless normal extraction clearly fails.

## Efficient reading workflow

After conversion:

1. Inspect the Markdown size and headings first.
2. Search for relevant keywords or headings.
3. Read only the relevant ranges.
4. Expand to neighboring sections only when necessary.
5. Summarize findings concisely.

Examples:

For a research paper:
- inspect title and abstract,
- locate Method / Experiments / Results / Conclusion as needed,
- do not automatically read References or appendices.

For folder organization:
- classify by filename, path, extension, and metadata first,
- convert/read a PDF only when its purpose cannot be inferred safely.

## Multi-agent policy

When used in an orchestrated workflow:

- Only one worker should perform the PDF conversion/initial inspection.
- That worker should return a concise summary plus relevant section names.
- Other workers should use the generated Markdown or summary instead of rereading the PDF.
- The Lead should not reread the entire document unless required for verification.

## OCR fallback

PyMuPDF4LLM can support OCR when appropriate, but OCR should not be forced by default.

If a PDF produces little or no useful text:
1. report that normal extraction appears insufficient,
2. determine whether the document is scanned/image-based,
3. use OCR only if needed.
