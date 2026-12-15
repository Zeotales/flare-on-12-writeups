\# Stage 05: ntfsm



\## Overview

\* \*\*Challenge File:\*\* `ntfsm.exe`

\* \*\*Format:\*\* Windows PE Executable implementing a large Finite State Machine (FSM)

\* \*\*Tools Used:\*\* Ghidra, Python 3 (`collections`, `struct`)



\## Static Analysis

1\. \*\*Initial Triage:\*\* Inspected strings and control-flow structure in Ghidra, revealing a massive switch state machine spanning tens of thousands of states.

2\. \*\*State Transition Logic:\*\* Each state reads a single input character, compares it against one or more expected byte values, and updates a state variable (`state\_id`) to transition to the next node—or jumps to a dead-end state on mismatch.

3\. \*\*Why Manual Tracing Fails:\*\* Stepping through thousands of states manually is infeasible, while dynamic brute forcing hits exponential branching without knowing which transitions lead to the accepting state.

4\. \*\*Graph Modeling \& Pathfinding:\*\* Extracted the state transition edges `(current\_state, input\_char) -> next\_state` statically from the disassembled binary and used Breadth-First Search (BFS) in Python to find the exact character path from the initial state (`0`) to the target success state.



\## Solution

`parse\_fsm.py` models the extracted state-transition table as a directed graph and runs BFS to reconstruct the winning input string automatically.



\### Running the Solver

```bash

python parse\_fsm.py

```
ALSO : Sample state-transition graph demonstrating the BFS solver structure
    (In the full binary, transitions are parsed directly from the PE's jump/state table)


