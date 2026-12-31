# AI Campus Pathfinding & Smart Route Optimizer

COMP-212L Programming for AI Lab - Semester Project

Group:
- Abdul Samad Sabir (B25F2488AI089) - Lead, A* Search Agent
- Obaid Ali (B25F2551AI097) - Grid & Terrain Data
- Muhammad bin Asif (B25F0668AI060) - Streamlit Interface

## How to run
Install libraries:
    pip install -r requirements.txt

Run console version:
    python campus_pathfinder.py

Run Streamlit interface:
    streamlit run app.py

## Features
- Campus grid as NumPy array (1 path, 3 crowded, 5 stairs, 0 building)
- A* heuristic search (Manhattan distance, priority queue)
- BFS for comparison
- Dynamic re-routing when a corridor is blocked
- Pandas analytics log (route_log.csv)
- OOP: Grid, Node, Pathfinder classes
