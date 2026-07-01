import sys
import os
import pypdf
import pdfplumber


def get_page_ranges(total_pages, num_splits):
    base = total_pages // num_splits
    remainder = total_pages % num_splits
    ranges = []
    start = 0
    for i in range(num_splits):
        end = start + base + (1 if i < remainder else 0)
        ranges.append((start, end))
        start = end
    return ranges


def extract_markdown(pdf_path, start_page, end_page, part_num, total_parts, stem):
    lines = [f"# {stem} — Part {part_num} of {total_parts} (Pages {start_page + 1}–{end_page})\n"]
    with pdfplumber.open(pdf_path) as pdf:
        for i in range(start_page, end_page):
            page = pdf.pages[i]
            text = page.extract_text()
            lines.append(f"\n## Page {i + 1}\n")
            if text and text.strip():
                lines.append(f"\n{text.strip()}\n")
            else:
                lines.append("\n*No extractable text on this page.*\n")
            lines.append("\n---\n")
    return "".join(lines)


def split_pdf(file_path, num_splits):
    file_path = os.path.abspath(file_path)
    if not os.path.isfile(file_path):
        print(f"Error: file not found — {file_path}")
        sys.exit(1)

    stem = os.path.splitext(os.path.basename(file_path))[0]
    out_dir = os.path.dirname(file_path)

    with pypdf.PdfReader(file_path) as reader:
        total_pages = len(reader.pages)
        print(f"Pages in PDF: {total_pages}")

        if num_splits < 1 or num_splits > total_pages:
            print(f"Error: splits must be between 1 and {total_pages}")
            sys.exit(1)

        ranges = get_page_ranges(total_pages, num_splits)

        for i, (start, end) in enumerate(ranges, start=1):
            part_label = f"{stem}_{i}"

            writer = pypdf.PdfWriter()
            for p in range(start, end):
                writer.add_page(reader.pages[p])

            pdf_out = os.path.join(out_dir, f"{part_label}.pdf")
            with open(pdf_out, "wb") as f:
                writer.write(f)

            md_content = extract_markdown(file_path, start, end, i, num_splits, stem)
            md_out = os.path.join(out_dir, f"{part_label}.md")
            with open(md_out, "w", encoding="utf-8") as f:
                f.write(md_content)

            print(f"  Created: {part_label}.pdf  (pages {start + 1}–{end})  +  {part_label}.md")

    print(f"\nDone. {num_splits} split(s) written to: {out_dir}")


def main():
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("PDF file path: ").strip().strip('"')

    with pypdf.PdfReader(os.path.abspath(file_path)) as reader:
        total_pages = len(reader.pages)

    print(f"Pages in PDF: {total_pages}")

    try:
        num_splits = int(input("Number of splits: ").strip())
    except ValueError:
        print("Error: enter a valid integer")
        sys.exit(1)

    split_pdf(file_path, num_splits)


if __name__ == "__main__":
    main()
