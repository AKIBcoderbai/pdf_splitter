# PDF Splitter

Split large PDFs into smaller parts. Each part gets a PDF (for human reading) and a Markdown file (for feeding to LLMs).

## Why

LLMs lose context on large PDFs. Split once, feed parts one by one.

## Output

For `alu.pdf` split into 4:

```
alu_1.pdf   alu_1.md
alu_2.pdf   alu_2.md
alu_3.pdf   alu_3.md
alu_4.pdf   alu_4.md
```

Original `alu.pdf` is never modified.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
python pdf_splitter.py path/to/file.pdf
```

Or run without args and enter the path when prompted:

```bash
python pdf_splitter.py
```

**Example session:**

```
PDF file path: C:\docs\alu.pdf
Pages in PDF: 20
Number of splits: 4
  Created: alu_1.pdf  (pages 1–5)  +  alu_1.md
  Created: alu_2.pdf  (pages 6–10)  +  alu_2.md
  Created: alu_3.pdf  (pages 11–15)  +  alu_3.md
  Created: alu_4.pdf  (pages 16–20)  +  alu_4.md

Done. 4 split(s) written to: C:\docs
```

## Notes

- Splits are equal-sized; if pages don't divide evenly, extra pages go to the last part.
- Scanned PDFs (image-only) produce `.md` files with a "no extractable text" note per page.
- Output files are written to the **same directory** as the source PDF.

## Dependencies

| Package | Purpose |
|---|---|
| `pypdf` | Read and write PDF pages |
| `pdfplumber` | Extract text for Markdown output |
