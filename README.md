<div align="center">
 
<!-- ANIMATED HEADER -->
<a href="#how-it-works">
  <img src="https://readme-typing-svg.demolab.com?font=Oswald&weight=700&size=28&duration=3200&pause=1000&color=FF6347&center=true&vCenter=true&multiline=true&repeat=true&width=860&height=95&lines=WAVEFRONT+PATH+PLANNER+%7C+8-POINT+BFS;FIND+THE+SHORTEST+PATH+BY+LETTING+A+WAVE+SPREAD" alt="Wavefront Path Planner" />
</a>
 
### **Spread the Wave. Read the Numbers. Walk Downhill.**
 
*Drop a stone at the goal and watch the ripples travel through the maze. Every cell learns how many steps it is from the goal, and the robot simply follows the numbers down to a collision-free shortest path.*
 
<br>
 
<!-- ACTION BUTTONS -->
<p>
  <a href="#getting-started"><img src="https://img.shields.io/badge/RUN_THE_PLANNER-FF6347?style=for-the-badge&logo=python&logoColor=white" alt="Run the planner" /></a>
  <a href="#results"><img src="https://img.shields.io/badge/SEE_THE_RESULTS-111111?style=for-the-badge" alt="See the results" /></a>
  <a href="#module-explorer"><img src="https://img.shields.io/badge/EXPLORE_THE_CODE-FF6347?style=for-the-badge&logo=github&logoColor=white" alt="Explore the code" /></a>
</p>
 
<br>
 
<!-- KPI STRIP -->
<table>
  <tr>
    <td align="center" width="240">
      <h2>O(R x C)</h2>
      <b>Linear Time</b><br />
      <sub>Every cell is visited once</sub>
    </td>
    <td align="center" width="240">
      <h2>8 Directions</h2>
      <b>8-Point Connectivity</b><br />
      <sub>Straight moves win ties over diagonals</sub>
    </td>
    <td align="center" width="240">
      <h2>58,564 Cells</h2>
      <b>242 x 242 Maze Solved</b><br />
      <sub>Plus the 14 x 20 reference map</sub>
    </td>
  </tr>
</table>
 
<br>
 
<!-- DRAG HERE (1/3): put the cursor on the empty line below and drag the SMALL MAP picture -->
 
 <img width="800" height="560" alt="WhatsApp Image 2026-12-08 at 21 11 35" src="https://github.com/user-attachments/assets/603dac5a-3197-4a2f-a4d7-b9e4eb229c7d" />

<!-- END OF PICTURE SPOT 1 -->
 
*Value map and optimal trajectory for `planner(map, 13, 2)`*
 
<br>
 
<!-- QUICK NAV -->
<p>
  <a href="#overview"><b>Overview</b></a> &nbsp;•&nbsp;
  <a href="#visual-showcase"><b>Showcase</b></a> &nbsp;•&nbsp;
  <a href="#the-challenge-and-our-solution"><b>Challenges</b></a> &nbsp;•&nbsp;
  <a href="#how-it-works"><b>How It Works</b></a> &nbsp;•&nbsp;
  <a href="#module-explorer"><b>Modules</b></a> &nbsp;•&nbsp;
  <a href="#results"><b>Results</b></a> &nbsp;•&nbsp;
  <a href="#complexity"><b>Complexity</b></a> &nbsp;•&nbsp;
  <a href="#team"><b>Team</b></a>
</p>
 
</div>
 
---
 
> [!IMPORTANT]
> **Core idea:** a wavefront planner does not search for the path. It first **labels the whole map** with distances from the goal (the `value_map`), and then extracting a shortest path is just a matter of always stepping to a strictly smaller number.
 
---
 
## Overview
 
This project implements a complete **2D Wavefront Path Planner** for Cairo University's *SBEG 207: Introduction to Algorithms*. Everything in the planning pipeline is written **from scratch** in plain Python: our own FIFO queue, our own grid copy and our own neighbour search. The only outside libraries are `scipy` (to read `maze.mat`) and `matplotlib` (to draw figures).
 
| Part | Role | Details | File |
| :--- | :--- | :--- | :---: |
| **Map loader** | Input and validation | Loads the maps, finds the goal, converts 1-based input to 0-based | `maps.py` |
| **Wavefront engine** | Distance field | BFS from the goal fills the `value_map` | `propagation.py` |
| **Trajectory extractor** | Path | Walks downhill from the start to the goal | `trajectory.py` |
 
The required call is:
 
```python
[value_map, trajectory] = planner(map, start_row, start_column)
```
 
| Test | Map size | Call |
| :--- | :---: | :--- |
| Reference map | 14 x 20 | `planner(map, 13, 2)` |
| Big maze (`maze.mat`) | 242 x 242 | `planner(map, 45, 4)` |
 
---
 
## Visual Showcase
 
### 01. Small Map: Value Map and Trajectory
 
Every cell shows its wave number. Blue is the start, green is the goal, coral is the path.
 
<!-- DRAG HERE (2/3): put the cursor on the empty line below and drag the SMALL MAP picture -->
 <img width="800" height="560" alt="WhatsApp Image 2026-12-08 at 21 11 35" src="https://github.com/user-attachments/assets/7f8d21da-6315-4ccb-920d-99cfa0d6a46c" />

 
<!-- END OF PICTURE SPOT 2 -->
 
### 02. Big Maze: 242 x 242 Trajectory
 
Numbers are hidden on large grids so the path line stays readable.
 
<!-- DRAG HERE (3/3): put the cursor on the empty line below and drag the MAZE picture -->
 
 <img width="800" height="800" alt="WhatsApp Image 2026-12-08 at 21 11 34" src="https://github.com/user-attachments/assets/7753df6c-c7be-4445-8f4a-3a6d6c5a211b" />

<!-- END OF PICTURE SPOT 3 -->
 
---
 
## The Challenge and Our Solution
 
A first, naive version of a wavefront planner runs into several traps. Here is how we handled each one:
 
| Naive Approach | Our Approach |
| :--- | :--- |
| **`list.pop(0)` as a queue:** `O(N)` per operation, which made the 242 x 242 maze slow. | **Custom queue with a head pointer:** `head += 1` gives `O(1)` dequeue. |
| **Mixing 1-based and 0-based coordinates:** the handout uses 1-based, Python uses 0-based, giving off-by-one errors. | **Convert once:** subtract 1 at the start, add 1 back only when saving the final `trajectory`. |
| **Equal cost for diagonals:** straight and diagonal steps both add `+1`, so paths zig-zag. | **Priority order + strict `<`:** cardinal directions first, and the first best neighbour is kept. |
| **Python negative indices:** `list[-1]` silently wraps to the other side of the map. | **Explicit bounds check:** `0 <= r < rows and 0 <= c < cols` before every read. |
| **Walls look "smaller" than the wave:** `0` and `1` are smaller than any wave value. | **Filter `v >= 2`:** only real wave cells can be chosen as the next step. |
| **Extra `visited` matrix:** doubles memory. | **In-place check:** walls are `1`, goal is `2`, unvisited is `0`, so `== 0` does everything. |
 
---
 
## How It Works
 
```mermaid
flowchart LR
    A[map + start] --> B[validate_start<br/>1-based to 0-based]
    B --> C[build_value_map<br/>BFS from the goal]
    C --> D[extract_trajectory<br/>walk downhill]
    D --> E[value_map + trajectory]
```
 
1. **Mark** the goal with `2`.
2. **Spread:** every free neighbour gets `goal + 1`, then their neighbours get `+ 1`, until all reachable cells are filled.
3. **Walk downhill:** from the start, step to the neighbour with the smallest value (strictly smaller than the current one) until the value `2` is reached.
 
**Map encoding**
 
| Value | Meaning |
| :---: | :--- |
| `0` | Free space |
| `1` | Obstacle or wall (including the outer border) |
| `2` | Goal cell |
 
**Neighbour priority** (so straight moves beat diagonals when values tie):
 
`Upper` → `Right` → `Lower` → `Left` → `Upper-Right` → `Lower-Right` → `Lower-Left` → `Upper-Left`
 
> [!TIP]
> **Why not just use `<=`?** With a strict `<` while backtracking, the planner keeps the *first* neighbour with the lowest value. Because the cardinal directions come first in the list, straight moves are preferred automatically.
 
---
 
## Module Explorer
 
Click a module to see what it does and how it is built:
 
<details open>
<summary><b>maps.py: Map Loading and Input Validation</b></summary>
<br>
 
* `load_maze()` reads `data/maze.mat` with `scipy.io.loadmat` and converts the NumPy array to nested Python lists with `.tolist()`.
* `load_small_map()` returns the hard-coded 14 x 20 reference map.
* `find_goal(grid)` scans row by row for the cell equal to `2` and returns its 0-based `(row, col)`, or `None`.
* `validate_start()` shifts the 1-based start to 0-based and raises a `ValueError` if there is no goal, the start is outside the grid, or the start is on a wall.
 
</details>
 
<details>
<summary><b>queue.py and grid.py: Custom Queue and Safe Copy</b></summary>
<br>
 
* `CustomQueue` is a list plus a `head` index. `dequeue()` does `head += 1` instead of `list.pop(0)`.
* `deep_copy_map()` copies the grid cell by cell, so the caller's map is never modified (a slice like `grid[:]` would still share the rows).
 
</details>
 
<details>
<summary><b>grid.py: 8-Point Neighbour Lookup</b></summary>
<br>
 
```python
NEIGHBOR_OFFSETS = (
    (-1, 0),   # 1. Upper
    (0, 1),    # 2. Right
    (1, 0),    # 3. Lower
    (0, -1),   # 4. Left
    (-1, 1),   # 5. Upper-Right
    (1, 1),    # 6. Lower-Right
    (1, -1),   # 7. Lower-Left
    (-1, -1),  # 8. Upper-Left
)
 
def get_prioritized_neighbors(grid, row, column):
    if not grid or not grid[0]:
        return []
 
    row_count = 0
    for _ in grid:
        row_count += 1
 
    column_count = 0
    for _ in grid[0]:
        column_count += 1
 
    free_neighbors = []
    for d_row, d_col in NEIGHBOR_OFFSETS:
        next_row = row + d_row
        next_col = column + d_col
 
        if 0 <= next_row < row_count and 0 <= next_col < column_count:
            if grid[next_row][next_col] != 1:
                free_neighbors.append((next_row, next_col))
 
    return free_neighbors
```
 
</details>
 
<details>
<summary><b>propagation.py: Wavefront BFS Engine</b></summary>
<br>
 
```python
from .grid import deep_copy_map, get_prioritized_neighbors
from .maps import find_goal
from .queue import CustomQueue
 
def build_value_map(grid):
    if not grid or not grid[0]:
        return []
 
    value_map = deep_copy_map(grid)
    goal = find_goal(value_map)
    if goal is None:
        return value_map
 
    queue = CustomQueue()
    queue.enqueue(goal)
 
    while not queue.is_empty():
        curr_row, curr_col = queue.dequeue()
        next_value = value_map[curr_row][curr_col] + 1
 
        for next_row, next_col in get_prioritized_neighbors(value_map, curr_row, curr_col):
            if value_map[next_row][next_col] == 0:
                value_map[next_row][next_col] = next_value
                queue.enqueue((next_row, next_col))
 
    return value_map
```
 
</details>
 
<details>
<summary><b>trajectory.py, planner.py and visualization.py: Path, API and Plots</b></summary>
<br>
 
* `extract_trajectory()` starts at the 1-based start cell, and while the value is not `2` it picks the neighbour with `v >= 2` that is strictly smaller than the current best. It returns `[]` for walls, out-of-bounds starts, unreachable cells, or a broken map (no infinite loop).
* `planner()` validates the start, builds the `value_map`, extracts the `trajectory` and returns `[value_map, trajectory]`.
* `visualization.py` draws the figures with `matplotlib`: numbers on small maps, a clean path line on the 242 x 242 maze.
 
</details>
 
---
 
## Usage Scenarios
 
| Scenario | Goal | What happens |
| :--- | :--- | :--- |
| **Reference map** | Check against the handout | `planner(map, 13, 2)` reproduces the exact `value_map` and the 20-cell trajectory. |
| **Big maze** | Test speed and scale | `planner(maze_map, 45, 4)` fills 58,564 cells in linear time and draws the path. |
| **Start on the goal** | Edge case | Returns `[[goal_row, goal_col]]`. |
| **Start on a wall or outside the map** | Invalid input | `validate_start` raises a clear `ValueError`; `extract_trajectory` returns `[]`. |
| **Map without a goal** | Malformed map | `find_goal` returns `None` and `validate_start` raises a `ValueError`. |
 
---
 
## Getting Started
 
```bash
# 1. Clone the repository
git clone <your-repo-url>
cd <your-repo-folder>
 
# 2. Install the two helper libraries
pip install scipy matplotlib
 
# 3. Make sure data/maze.mat exists, then run both tests
python main.py
```
 
**Use it in your own code**
 
```python
from wavefront_planner.maps import load_small_map
from wavefront_planner.planner import planner
 
grid = load_small_map()
value_map, trajectory = planner(grid, 13, 2)   # 1-based start row and column
 
print(trajectory)
# [[13, 2], [13, 3], ..., [4, 17], [3, 18]]
```
 
**Project structure**
 
```text
project/
|-- main.py                  # runs both tests, prints results, shows plots
|-- data/
|   `-- maze.mat             # 242 x 242 maze
`-- wavefront_planner/
    |-- __init__.py
    |-- maps.py              # load maps, find goal, validate start
    |-- queue.py             # CustomQueue (FIFO with head pointer)
    |-- grid.py              # deep_copy_map + get_prioritized_neighbors
    |-- propagation.py       # build_value_map (wavefront BFS)
    |-- trajectory.py        # extract_trajectory (backtracking)
    |-- planner.py           # planner(map, start_row, start_column)
    `-- visualization.py     # matplotlib plots
```
 
---
 
## Results
 
**Small map: `planner(map, 13, 2)`**
 
The planner reproduces every number of the reference `value_map` (the start `(13, 2)` has value `21`, the goal has value `2`). The 20-cell trajectory moves **Right** from `(13, 2)` to `(13, 11)`, **Upper-Right** diagonally from `(12, 12)` to `(7, 17)`, and then **Upper** into the goal `(3, 18)`.
 
**Big maze: `planner(maze_map, 45, 4)`**
 
On the 242 x 242 maze (58,564 cells) the goal is at `(5, 150)`, and the planner extracts a collision-free shortest path from `(45, 4)`.
 
---
 
## Complexity
 
`R` = rows, `C` = columns, `N = R x C`, `P` = path length.
 
| Function | Time | Space | Dominant operation |
| :--- | :---: | :---: | :--- |
| `get_prioritized_neighbors()` | O(1) | O(1) | Fixed 8-direction check |
| `CustomQueue` operations | O(1) | O(N) | Append and head-pointer advance |
| `deep_copy_map()` | O(N) | O(N) | Cell-by-cell clone |
| `build_value_map()` | O(N) | O(N) | Single-visit BFS |
| `extract_trajectory()` | O(P), at most O(N) | O(P) | Greedy descent |
| **Whole `planner()`** | **O(R x C)** | **O(R x C)** | **Optimal for grid search without a heuristic** |
 
---
 
## Technology Stack
 
```text
Language         ->  Python 3
Core algorithm   ->  Wavefront BFS, 8-point connectivity, written from scratch
Data structures  ->  CustomQueue (list + head pointer), manual 2D grid copy
File input       ->  scipy.io.loadmat (reads maze.mat only)
Visualization    ->  matplotlib (value map and trajectory plots only)
```
 
---
 
## Team
 
Cairo University, Faculty of Engineering, Systems & Biomedical Engineering
 
**Course:** SBEG 207: Introduction to Algorithms, Project 01
 
| | | |
| :---: | :---: | :---: |
| **Adam Diaa** | **Ahmed Mamdouh** | **Malak Osama** |
| **Nour Ahmed** | **Habiba Ahmed** | **Sama Mohamed** |
 
---
 
## Problems We Faced
 
The questions we had to answer while building the planner, and how we solved each one:
 
<details>
<summary><b>1. The MATLAB matrix is not a Python list</b></summary>
<br>
<code>loadmat</code> returns a NumPy array, which behaves differently from the nested lists used in the rest of our pure-Python code. <b>Solution:</b> convert it right away with <code>.tolist()</code> inside <code>load_maze()</code>, so every map has the same type.
</details>
 
<details>
<summary><b>2. Slow performance on large grids (maze.mat)</b></summary>
<br>
Using <code>list.pop(0)</code> for the queue takes <code>O(N)</code> per operation because Python shifts all remaining elements, which slowed the 242 x 242 maze. <b>Solution:</b> a custom queue with a pointer index (<code>head += 1</code>) gives <code>O(1)</code> dequeue.
</details>
 
<details>
<summary><b>3. 1-based vs 0-based indexing</b></summary>
<br>
The project inputs and the expected <code>trajectory</code> use 1-based coordinates (for example <code>(13, 2)</code>), while Python lists start at 0. <b>Solution:</b> subtract 1 from the coordinates at the start of the algorithm and add 1 back when appending to the final <code>trajectory</code>.
</details>
 
<details>
<summary><b>4. Tie-breaking and diagonal movement bias</b></summary>
<br>
The wavefront gives the same <code>+1</code> to straight and diagonal steps, so paths can zig-zag for no reason. <b>Solution:</b> put the cardinal directions first in <code>NEIGHBOR_OFFSETS</code> and use strict <code>v &lt; best_value</code> (not <code>&lt;=</code>) while backtracking, so straight moves are preferred.
</details>
 
<details>
<summary><b>5. Full-map propagation vs selective backtracking</b></summary>
<br>
The <code>value_map</code> must be filled for the entire map, even cells farther than the start, to match the required output format. <b>Solution:</b> run the BFS until the queue is empty, then start backtracking at the start cell and move only to strictly lower values, which naturally ignores the rest of the grid.
</details>
 
<details>
<summary><b>6. Python negative-index wrap-around</b></summary>
<br>
<code>list[-1]</code> does not raise an error in Python; it silently reads the last row or column, so the wave could leak to the opposite side of the map. <b>Solution:</b> an explicit bounds check <code>0 &lt;= r &lt; rows and 0 &lt;= c &lt; cols</code> before reading any neighbour.
</details>
 
<details>
<summary><b>7. Avoiding a separate visited matrix</b></summary>
<br>
A second boolean grid would double the memory. <b>Solution:</b> walls are <code>1</code>, the goal is <code>2</code> and unvisited free cells are <code>0</code>, so the single test <code>value_map[r][c] == 0</code> acts as an in-place visited check.
</details>
 
<details>
<summary><b>8. Walls and unreachable cells look smaller than the wave</b></summary>
<br>
The values <code>0</code> and <code>1</code> are smaller than any wave value, so a naive search for the minimum neighbour would step into a wall. <b>Solution:</b> accept only neighbours with <code>v &gt;= 2</code>.
</details>
 
<details>
<summary><b>9. A possible infinite loop while backtracking</b></summary>
<br>
On a broken value map, the current cell may have no smaller neighbour and the <code>while</code> loop would never end. <b>Solution:</b> a safety guard returns an empty trajectory in that case. The same idea handles starts on a wall, outside the map, or inside an enclosed pocket.
</details>
 
<details>
<summary><b>10. A map without a goal</b></summary>
<br>
Searching for a goal that does not exist would crash later inside the BFS. <b>Solution:</b> <code>find_goal</code> returns <code>None</code> and <code>validate_start</code> raises a clear <code>ValueError</code>.
</details>
 
<details>
<summary><b>11. Coding everything from scratch</b></summary>
<br>
Not being allowed to use <code>len()</code>, <code>enumerate()</code>, <code>copy.deepcopy</code> or <code>collections.deque</code> meant writing manual counters, our own copy function and our own queue. <b>Solution:</b> small helper functions (<code>deep_copy_map</code>, <code>CustomQueue</code>, manual row and column counting) used everywhere.
</details>
 
<details>
<summary><b>12. An unreadable plot on the big maze</b></summary>
<br>
Writing 58,564 numbers on a figure makes it unreadable. <b>Solution:</b> numbers are shown only on small maps; on the maze the path is drawn as a thin line.
</details>
 
---
 
## Future Ideas
 
- [ ] **Weighted diagonals:** use a cost of about 1.414 for diagonal steps (Dijkstra or A*) for physically shortest paths.
- [ ] **Automated tests:** unit tests for every module and a random-grid stress test.
- [ ] **Command-line interface:** pass a map file and start cell directly from the terminal.
 
---
 
<div align="center">
 
**Wavefront Path Planner** — *Spread the wave, follow the numbers.*  
SBEG 207: Introduction to Algorithms · Cairo University
 
</div>
 
