# Stage 03: Pretty Devilish File



## Overview

**Challenge File:** `pretty_devilish_file.pdf`

* **Format:** Malicious-Styled PDF Document with Embedded Streams & Obfuscated Objects

* **Tools Used:** Python 3 (`zlib`, `re`), raw byte/hex inspection



## Static Analysis

1. **Safe Initial Triage:** Treated the sample as an untrusted document—avoided opening it in a PDF reader so no embedded `/OpenAction`, `/AA` (Additional Actions), or JavaScript payloads could trigger.

2. **Object & Dictionary Enumeration:** Parsed raw indirect objects (`<num> <gen> obj ... endobj`) and inspected suspicious PDF dictionary keywords (`/OpenAction`, `/JS`, `/JavaScript`, `/EmbeddedFile`, `/Filter`).

3. **Stream Extraction (`FlateDecode`):** Located compressed object streams (`stream ... endstream`) using `/FlateDecode` compression and decompressed them statically with Python's `zlib` module.

4. **Payload Reconstruction:** Extracted embedded script/hex blocks and secondary payload fragments hidden across non-rendered PDF objects, then decoded the multi-stage obfuscation to recover the flag.



## Solution

The extraction script (`extract_pdf.py`) scans any raw PDF file for indirect objects, flags suspicious action dictionaries, decompresses `FlateDecode` streams, and dumps decoded text/scripts safely for offline review.



### Running the Solver

```bash

python extract_pdf.py path/to/pretty_devilish_file.pdf

```



