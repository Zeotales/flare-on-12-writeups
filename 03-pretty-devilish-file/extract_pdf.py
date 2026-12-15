
import re
import sys
import zlib
from pathlib import Path

SUSPICIOUS_KEYWORDS = (
    b"/OpenAction",
    b"/AA",
    b"/JavaScript",
    b"/JS",
    b"/EmbeddedFile",
    b"/Launch",
)


def extract_pdf_streams(pdf_path: Path) -> None:
    raw_data = pdf_path.read_bytes()
    print(f"[+] Loaded {pdf_path.name} ({len(raw_data)} bytes)")

    for keyword in SUSPICIOUS_KEYWORDS:
        hits = raw_data.count(keyword)
        if hits:
            print(f"[!] Found suspicious keyword {keyword.decode()}: {hits} occurrence(s)")

    object_pattern = re.compile(rb"(\d+\s+\d+\s+obj)(.*?)(endobj)", re.DOTALL)
    stream_pattern = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.DOTALL)

    extracted_count = 0
    for obj_match in object_pattern.finditer(raw_data):
        header = obj_match.group(1).decode(errors="replace")
        body = obj_match.group(2)

        stream_match = stream_pattern.search(body)
        if not stream_match:
            continue

        stream_bytes = stream_match.group(1)
        extracted_count += 1

        if b"/FlateDecode" in body:
            try:
                decompressed = zlib.decompress(stream_bytes)
                preview = decompressed[:200].decode("utf-8", errors="replace").strip()
                print(f"\n[+] {header} (FlateDecode -> {len(decompressed)} bytes)")
                print(f"    Preview: {preview!r}")
            except zlib.error as err:
                print(f"\n[-] {header}: zlib decompression failed ({err})")
        else:
            preview = stream_bytes[:200].decode("utf-8", errors="replace").strip()
            print(f"\n[+] {header} (Raw Stream -> {len(stream_bytes)} bytes)")
            print(f"    Preview: {preview!r}")

    print(f"\n[+] Total streams inspected: {extracted_count}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf.py <path_to_pdf>")
        sys.exit(1)
     target = Path(sys.argv[1])
    if not target.is_file():
        print(f"[-] File not found: {target}")
        sys.exit(1)

    extract_pdf_streams(target)

if __name__ == "__main__":
    main()
