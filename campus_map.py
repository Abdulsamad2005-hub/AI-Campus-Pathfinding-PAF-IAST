# AI Campus Pathfinding - Campus Map Data (PROTOTYPE - will be updated)
# PAF-IAST Mang, Haripur - drawn campus layout, more places added
import numpy as np

# Grid codes: 1 road/path, 2 green/lawn, 3 crowded, 5 stairs, 0 building, 9 lake
ROWS, COLS = 24, 32

def build_campus():
    g = np.full((ROWS, COLS), 2)          # green area everywhere
    g[11, :] = 1; g[12, :] = 1            # main road horizontal
    g[:, 4] = 1; g[:, 15] = 1; g[:, 27] = 1   # vertical roads
    g[5, 4:28] = 1; g[18, 4:28] = 1       # ring roads
    # Mang Dam lake in middle (blocked)
    g[7:11, 18:26] = 9
    # Buildings (blocked)
    buildings = {
        "Admin Block": (2, 6, 4, 10),
        "Academic Block C1": (2, 17, 4, 22),
        "Academic Block C2": (2, 23, 4, 27),
        "School of Computing": (7, 6, 10, 11),
        "SinoPak AI Centre": (7, 12, 10, 15),
        "Central Library": (13, 6, 16, 11),
        "Lecture Halls": (13, 12, 16, 15),
        "Boys Hostel No. 1": (19, 6, 22, 11),
        "Girls Hostel": (19, 12, 22, 15),
        "Cafeteria": (13, 17, 15, 20),
        "Mosque": (13, 22, 15, 25),
        "Auditorium": (19, 17, 22, 21),
        "Technology Park": (19, 23, 22, 27),
        "Football Ground": (2, 28, 5, 31),
        "Volleyball Court": (7, 28, 9, 31),
        "Open Gym": (10, 28, 11, 31),
        "Parking": (19, 28, 22, 31),
    }
    for name, (r1, c1, r2, c2) in buildings.items():
        g[r1:r2+1, c1:c2+1] = 0
    g[11, 20:24] = 3   # crowded area near cafeteria road
    g[5, 15] = 5       # stairs
    return g, buildings

PLACES = {
    "Main Gate": (11, 0),
    "Admin Block": (5, 8),
    "Academic Block C1": (5, 19),
    "Academic Block C2": (5, 25),
    "School of Computing": (11, 8),
    "SinoPak AI Centre": (11, 13),
    "Central Library": (12, 8),
    "Lecture Halls": (12, 13),
    "Boys Hostel No. 1": (18, 8),
    "Girls Hostel": (18, 13),
    "Cafeteria": (12, 18),
    "Mosque": (12, 23),
    "Auditorium": (18, 19),
    "Technology Park": (18, 25),
    "Football Ground": (5, 27),
    "Volleyball Court": (11, 27),
    "Open Gym": (12, 27),
    "Parking": (18, 27),
    "Mang Dam Lake": (11, 21),
}
