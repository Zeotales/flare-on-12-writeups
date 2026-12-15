\# Stage 04: UnholyDragon



\## Overview

\* \*\*Challenge File:\*\* `UnholyDragon.exe`

\* \*\*Format:\*\* Windows 32-bit / 64-bit Portable Executable (PE)

\* \*\*Tools Used:\*\* Ghidra, Python 3 (`struct`, `hashlib`)



\## Static Analysis

1\. \*\*Initial Triage:\*\* Inspected the PE headers, section table, and imported Windows APIs without executing the binary. Identified custom self-decoding / integrity-checking logic inside the main routine.

2\. \*\*Ghidra Disassembly:\*\* Loaded the executable into \*\*Ghidra\*\* and traced `main()` to locate a multi-stage payload decryption loop.

3\. \*\*Corruption \& Integrity Check Discovery:\*\* Static control-flow analysis showed that specific bytes or header fields in the binary had been intentionally altered, causing the decryption key derivation routine to produce corrupted output unless the original values were restored.

4\. \*\*Key Recovery \& Decoding:\*\* Reconstructed the expected byte sequence in Ghidra by analyzing the downstream validation checks and magic bytes, then automated the binary patching and payload decoding in Python.



\## Solution

`patch\_and\_decode.py` repairs the corrupted offsets in a copy of the binary (leaving the original sample untouched) and executes the inverse transformation to extract the recovered payload.



\### Running the Solver

```bash

python patch\_and\_decode.py path/to/UnholyDragon.exe

```



