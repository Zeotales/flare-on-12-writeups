# Stage 01: Drill Baby Drill!



## Overview

* **Challenge File:** `DrillBabyDrill.py` (accompanied by a PyInstaller-packaged `DrillBabyDrill.exe`)

* **Format:** Python 3 - Pygame Source Code

* **Tools Used:** Static code review, Python 3



## Static Analysis

1. **Initial Triage:** The archive provides both a compiled Windows executable and the original `DrillBabyDrill.py` game script, allowing direct static source inspection without executing the binary.

2. **Locating Flag Generation:** Searching the script for flag output reveals `GenerateFlagText(bear_sum)`, which right-shifts `bear_sum` by 8 bits (`key = sum >> 8`) and decodes a hardcoded byte array using an incremental XOR routine (`ord(encoded[i]) ^ (key + i)`).

3. **Tracing `bear_sum`:** `bear_sum` starts at `1` and multiplies by `player.x` (`bear_sum *= player.x`) every time the drill reaches a buried teddy bear across all five levels (`California`, `Ohio`, `Death Valley`, `Mexico`, and `The Grand Canyon`).

4. **Identifying Safe Coordinates:** Inspecting the map generator shows how boulders are placed across the horizontal grid:

&#x20;  ```python

&#x20;  for i in range(0, tiles_width):

&#x20;      if i != len(LevelNames[current_level]):

&#x20;          boulder_layout.append(random.randint(2, max_drill_level))

&#x20;      else:

&#x20;          boulder_layout.append(-1)

&#x20;  ```

&#x20;  Every column contains a boulder except the x-coordinate equal to `len(LevelNames[current_level])`.



## Solution

Multiplying the character lengths of all five level names yields the exact `bear_sum` value (`10 * 4 * 12 * 6 * 16 = 46080`). Passing this value into `GenerateFlagText()` recovers the flag immediately without playing through the game.



### Running the Solver

```bash

python solve.py

```



