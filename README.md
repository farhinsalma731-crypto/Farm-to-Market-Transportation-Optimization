# Farm to Market Transportation Optimization

Plans truck routes that collect produce from farms and deliver it to a central market
at minimum cost (a Capacitated Vehicle Routing Problem).

**Method:** Clarke-Wright savings heuristic (merges routes while respecting truck capacity)
+ 2-opt local search per route, compared with a naive "one truck per farm" baseline.

## Quick start (VS Code)
1. Install Python 3.9+ and the VS Code **Python** extension (VS Code will suggest it).
2. File > Open Folder > select `farm_to_market`.
3. Open the terminal (Ctrl+`) and run ONE of:
   - **Windows:** `run.bat`
   - **Mac/Linux:** `./run.sh`

   This creates `.venv`, installs numpy + matplotlib, and runs the project.
4. Afterwards: Ctrl+Shift+P > **Python: Select Interpreter** > choose `.venv`, then press **F5**
   (or the Run button on `main.py`).

Two map windows open (baseline vs optimized). Close them to finish.

## Options
`python main.py --farms 40 --capacity 2500 --seed 7` and `--no-show` (save images only).
F5 has ready configs for these. Ctrl+Shift+B runs the project task.

## Output (`outputs/`)
`baseline_routes.png`, `optimized_routes.png`, `optimized_routes.csv`

## Structure
- `main.py` entry point
- `src/data.py` farms, supply, costs (replace with your real data)
- `src/solver.py` algorithms
- `src/visualize.py` map plots
- `tests/` pytest tests
