\# Stage 02: Project Chimera



\## Overview

\* \*\*Challenge File:\*\* `project\_chimera.py`

\* \*\*Format:\*\* Obfuscated Python 3.12 Script with Nested Marshaled Bytecode

\* \*\*Tools Used:\*\* Python `dis`, `zlib`, `marshal`, static bytecode analysis



\## Static Analysis

1\. \*\*Initial Triage:\*\* Inspecting `project\_chimera.py` reveals a compressed blob (`encrypted\_sequencer\_data`) decompressed with `zlib` and passed directly into `exec(marshal.loads(...))`.

2\. \*\*Version Identification:\*\* The outer script uses Python 3.12 nested f-string syntax (`f"...{f'...'}"`), confirming the inner `marshal` code object was compiled for \*\*Python 3.12\*\*.

3\. \*\*Bytecode Disassembly (`dis`):\*\* Instead of executing `exec()`, the marshaled code object was inspectedusing `dis.dis()`. Disassembly uncovered a second nested `zlib` + `marshal` payload (`<genetic\_sequencer>`) containing the main authentication routine.

4\. \*\*Authentication \& Key Recovery:\*\*

&#x20;  \* The inner bytecode queries the active system username via `os.getlogin()`, encodes it to bytes, and transforms each byte using `(byte ^ (idx + 42))`.

&#x20;  \* The resulting byte sequence is compared against a hardcoded target signature (`EXPECTED\_SIGNATURE`).

&#x20;  \* Once the expected username (`G0ld3n\_Dr4g0n\_R3s34rch3r` / `Lead Researcher` key) is verified, it serves as the key to decrypt `ENCRYPTED\_CHIMERA\_FORMULA` using \*\*ARC4 (RC4)\*\* and reveal the flag.



\## Solution

Rather than modifying system environment variables or running the untrusted `exec()` chain, `deobfuscate.py` statically unpacks the marshaled layers, inspects code bytecode via `dis`, reverses the XOR username check, and decrypts the final flag payload. To run the solver; (python deobfuscate.py)



