\# Stage 01: Drill Baby Drill!



\## Overview

\* \*\*Challenge File:\*\* `DrillBabyDrill.py` (accompanied by a PyInstaller-packaged `DrillBabyDrill.exe`)

\* \*\*Format:\*\* Python 3 - Pygame Source Code

\* \*\*Tools Used:\*\* Static code review, Python 3



\## Static Analysis

1\. \*\*Initial Triage:\*\* The archive provides both a compiled Windows executable and the original `DrillBabyDrill.py` game script, allowing direct static source inspection without executing the binary.

2\. \*\*Locating Flag Generation:\*\* Searching the script for flag output reveals `GenerateFlagText(bear\_sum)`, which right-shifts `bear\_sum` by 8 bits (`key = sum >> 8`) and decodes a hardcoded byte array using an incremental XOR routine (`ord(encoded\[i]) ^ (key + i)`).

3\. \*\*Tracing `bear\_sum`:\*\* `bear\_sum` starts at `1` and multiplies by `player.x` (`bear\_sum \*= player.x`) every time the drill reaches a buried teddy bear across all five levels (`California`, `Ohio`, `Death Valley`, `Mexico`, and `The Grand Canyon`).

4\. \*\*Identifying Safe Coordinates:\*\* Inspecting the map generator shows how boulders are placed across the horizontal grid:

&#x20;  ```python

&#x20;  for i in range(0, tiles\_width):

&#x20;      if i != len(LevelNames\[current\_level]):

&#x20;          boulder\_layout.append(random.randint(2, max\_drill\_level))

&#x20;      else:

&#x20;          boulder\_layout.append(-1)

&#x20;  ```

&#x20;  Every column contains a boulder except the x-coordinate equal to `len(LevelNames\[current\_level])`.



\## Solution

Multiplying the character lengths of all five level names yields the exact `bear\_sum` value (`10 \* 4 \* 12 \* 6 \* 16 = 46080`). Passing this value into `GenerateFlagText()` recovers the flag immediately without playing through the game.



\### Running the Solver

```bash

python solve.py

```



