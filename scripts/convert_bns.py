import os
import re
import csv

# use PyPDF2 which is generally faster for simple text extraction
import PyPDF2

# This script parses the Bharatiya Nyaya Sanhita PDF and
# generates a CSV with columns matching ipc_sections.csv file.
# usage: python scripts/convert_bns.py

def clean_text(t: str) -> str:
    # collapse whitespace and remove newlines
    return re.sub(r"\s+", " ", t.strip())


def extract_rows(pdf_path: str):
    # use PyPDF2 to read pages incrementally
    reader = PyPDF2.PdfReader(pdf_path)
    sections = {}
    current = None

    for page in reader.pages:
        text = page.extract_text() or ""
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            m = re.match(r"^(\d+)\.\s*(.*)$", line)
            if m:
                num = m.group(1)
                rest = m.group(2)
                current = num
                sections[num] = rest
            else:
                if current:
                    sections[current] += " " + line

    rows = []
    for num, full in sections.items():
        if not re.search(r"\b(Whoever|shall|punish|punishable|imprison|liable)\b", full, re.IGNORECASE):
            continue
        if "—" in full:
            title_part, body = full.split("—", 1)
        elif "-" in full:
            title_part, body = full.split("-", 1)
        else:
            parts = full.split(".", 1)
            title_part = parts[0]
            body = parts[1] if len(parts) > 1 else ""
        title = clean_text(title_part)
        body = clean_text(body)
        expl = body.split(".")[0]
        pun = ""
        pun_match = re.search(r"punis[hhed]{1,3}.*?\.(?: |$)", body, re.IGNORECASE)
        if pun_match:
            pun = clean_text(pun_match.group(0))
        kw = ",".join(re.findall(r"\w+", title.lower()))
        rows.append({
            "act_name": "BNS",
            "section_number": num,
            "explanation": expl,
            "punishment": pun,
            "keywords": kw,
        })
    rows.sort(key=lambda r: int(r['section_number']))
    return rows


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    pdf_path = os.path.join(root, "BNS.pdf")
    out_path = os.path.join(root, "data", "bns_sections.csv")

    if not os.path.exists(pdf_path):
        print("PDF file not found at", pdf_path)
        return

    rows = extract_rows(pdf_path)
    print(f"Extracted {len(rows)} sections")

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["act_name","section_number","explanation","punishment","keywords"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print("CSV written to", out_path)


if __name__ == "__main__":
    main()
