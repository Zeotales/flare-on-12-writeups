# \# Flare-On 12 Reverse Engineering Write-Ups (Stages 1–6) 

# 

# Static analysis notes, technical write-ups, and custom Python automation scripts for Mandiant / Google Cloud's \*\*Flare-On 12\*\* Reverse Engineering Challenge (Sep – Oct 2025).

# 

# \## Challenge Index

# 

# | Stage | Challenge Name | Primary Format / Tech | Key Techniques \& Tools |

# | :--- | :--- | :--- | :--- |

# | \*\*01\*\* | Drill Baby Drill! | Python Game Script | Source code review, logic tracing |

# | \*\*02\*\* | Project Chimera | Obfuscated Python / Bytecode | `dis` module, `marshal` unpacking, XOR decoding |

# | \*\*03\*\* | Pretty Devilish File | Malicious-styled PDF | Raw PDF object inspection, stream extraction |

# | \*\*04\*\* | UnholyDragon | Windows PE Executable | Ghidra disassembly, header/byte patching |

# | \*\*05\*\* | ntfsm | Windows PE + NTFS ADS | Ghidra control-flow analysis, Finite State Machine (FSM) traversal |

# | \*\*06\*\* | Chain of Demands | Windows PE / Crypto Logic | Static reverse engineering, custom PRNG/LCG reversal |

# 

# \## Core Toolkit

# \* \*\*Disassembly and Decompilation:\*\* Ghidra

# \* \*\*Bytecode \& Scripting Analysis:\*\* Python 3 (`dis`, `marshal`, `struct`), static text/hex inspection

# \* \*\*Automation:\*\* Custom Python solver scripts for multi-layered XOR, stream extraction, and state-machine pathfinding

# 

# \## Key Takeaways

# \* Safely triaged unfamiliar file structures (PE executables, marshaled bytecode, and malformed PDFs) purely through static inspection without executing untrusted payloads.

# \* Automated repetitive decoding and state-traversal tasks in Python to reduce manual reverse engineering overhead.



