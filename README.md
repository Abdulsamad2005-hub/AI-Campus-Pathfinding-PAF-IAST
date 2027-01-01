# AI Campus Pathfinding & Smart Route Optimizer (PAF-IAST)

COMP-212L Programming for AI Lab - Semester Project
Pak-Austria Fachhochschule, Mang, Haripur

Group: Abdul Samad Sabir (B25F2488AI089, Lead), Obaid Ali (B25F2551AI097),
Sammar Shoaib Abbasi (B25F2033AI104)

Our project is complete. All promised features are made and working:
A* agent, BFS comparison, dynamic re-routing, Pandas route analytics,
OOP Grid/Node/Pathfinder classes, Streamlit interface, exact campus
boundary, car roads, walking shortcuts, GPS-calibrated real distances,
interactive 2D map and 3D animated campus application. We are enhancing
it more with real campus data so the application becomes full-fledged real.

## Folder structure
- src/ : source code (campus_pathfinder.py, app.py, campus_map.py, requirements.txt)
- notebook/ : executed project notebook
- maps_and_visuals/ : campus maps, 3D views, route visual, charts, route log

## Run
    cd src
    pip install -r requirements.txt
    python campus_pathfinder.py
    streamlit run app.py

GitHub: https://github.com/Abdulsamad2005-hub/AI-Campus-Pathfinding-PAF-IAST

## Open the app (instructor)
Double-click `index.html` in this folder. The 3D campus application
opens in the browser: search places, Directions with A* / BFS,
Walk (shortcuts) or Car (roads only), real meter distances,
Day / Sunset / Night, Layers and 360 Flyover.
Python core + Streamlit interface are in `src/`.
