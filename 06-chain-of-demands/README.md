\# Stage 06: Chain of Demands



\## Overview

\* \*\*Challenge File:\*\* `chain\_of\_demands.exe`

\* \*\*Format:\*\* Windows PE Executable with Custom PRNG \& Multi-Layer Encryption

\* \*\*Tools Used:\*\* Ghidra, Python 3 (`struct`)



\## Static Analysis

1\. \*\*Initial Triage:\*\* Analyzed the binary's imports, strings, and data sections in Ghidra, isolating a custom keystream generation routine feeding into a multi-stage buffer transformation.

2\. \*\*PRNG / LCG Identification:\*\* Reversing the arithmetic instructions in the keystream generator revealed a Linear Congruential Generator (LCG) (`state = (a \* state + c) mod m`) producing pseudo-random bytes used to mask the target flag buffer.

3\. \*\*Seed \& Constant Extraction:\*\* Extracted the multiplier (`a`), increment (`c`), modulus (`m`), and initial seed directly from the `.rdata` / `.text` constants in Ghidra without running the executable.

4\. \*\*Automated Flag Recovery:\*\* Implemented the exact LCG state progression and inverse XOR/byte-shuffling routine in Python to recover the plaintext flag.



\## Solution

`break\_lcg.py` replicates the binary's deterministic PRNG sequence from its recovered constants and reverses the multi-layered encoding to output the flag cleanly.



\### Running the Solver

```bash

python break\_lcg.py

```



