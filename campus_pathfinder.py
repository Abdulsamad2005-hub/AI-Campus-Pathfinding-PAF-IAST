# AI Campus Pathfinding & Smart Route Optimizer
# COMP-212L Programming for AI Lab - Semester Project
# Abdul Samad Sabir (B25F2488AI089), Obaid Ali, Muhammad bin Asif
#
# Campus is a grid. Each cell has a movement cost:
#   1 = open path, 3 = crowded area, 5 = stairs, 0 = building / wall
# A* search agent finds the lowest cost route.
# BFS is also implemented so we can compare both.

import heapq
import time
from collections import deque

import numpy as np
import pandas as pd


class Node:
    # One cell of the campus grid
    def __init__(self, row, col, cost):
        self.row = row
        self.col = col
        self.cost = cost

    def is_blocked(self):
        return self.cost == 0


class Grid:
    # The campus map stored as a NumPy array
    def __init__(self):
        # 10 x 10 campus grid
        self.map = np.array([
            [1, 1, 1, 0, 1, 1, 1, 1, 3, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 3, 1],
            [1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
            [1, 1, 1, 0, 5, 5, 1, 1, 1, 0],
            [0, 0, 1, 0, 1, 0, 0, 1, 0, 0],
            [1, 1, 1, 1, 1, 1, 3, 1, 1, 1],
            [1, 0, 0, 1, 0, 1, 3, 0, 0, 1],
            [1, 0, 1, 1, 0, 1, 1, 1, 0, 1],
            [1, 1, 1, 0, 0, 1, 0, 1, 1, 1],
            [3, 3, 1, 1, 1, 1, 1, 0, 1, 1],
        ])
        self.rows = self.map.shape[0]
        self.cols = self.map.shape[1]
        # named places on campus: name -> (row, col)
        self.places = {
            "Main Gate": (0, 0),
            "Library": (0, 9),
            "CS Block": (2, 4),
            "Cafeteria": (5, 6),
            "Hostel": (9, 9),
            "Mosque": (9, 0),
            "Admin Block": (5, 0),
        }

    def node(self, row, col):
        return Node(row, col, int(self.map[row][col]))

    def neighbours(self, row, col):
        result = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            r, c = row + dr, col + dc
            if 0 <= r < self.rows and 0 <= c < self.cols:
                if not self.node(r, c).is_blocked():
                    result.append((r, c))
        return result

    def block_cell(self, row, col):
        # corridor closed for maintenance
        self.map[row][col] = 0

    def add_congestion(self, row, col):
        # area became crowded, cost goes up
        if self.map[row][col] != 0:
            self.map[row][col] = 3

    def show(self, path=None):
        symbols = {0: "#", 1: ".", 3: "~", 5: "S"}
        path_set = set(path) if path else set()
        for r in range(self.rows):
            line = ""
            for c in range(self.cols):
                if path and (r, c) == path[0]:
                    line += "A "
                elif path and (r, c) == path[-1]:
                    line += "B "
                elif (r, c) in path_set:
                    line += "* "
                else:
                    line += symbols[int(self.map[r][c])] + " "
            print(line)


class Pathfinder:
    # A* and BFS search agents
    def __init__(self, grid):
        self.grid = grid
        self.log = []   # every search is logged for analytics

    def heuristic(self, a, b):
        # Manhattan distance
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def astar(self, start, goal):
        start_time = time.time()
        open_list = []
        heapq.heappush(open_list, (0, start))
        came_from = {start: None}
        cost_so_far = {start: 0}
        explored = 0

        while open_list:
            _, current = heapq.heappop(open_list)
            explored += 1
            if current == goal:
                break
            for nxt in self.grid.neighbours(current[0], current[1]):
                new_cost = cost_so_far[current] + int(self.grid.map[nxt[0]][nxt[1]])
                if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                    cost_so_far[nxt] = new_cost
                    priority = new_cost + self.heuristic(nxt, goal)
                    heapq.heappush(open_list, (priority, nxt))
                    came_from[nxt] = current

        path = self.make_path(came_from, start, goal)
        total = cost_so_far.get(goal, -1)
        self.add_log("A*", start, goal, path, total, explored, start_time)
        return path, total, explored

    def bfs(self, start, goal):
        start_time = time.time()
        queue = deque([start])
        came_from = {start: None}
        explored = 0

        while queue:
            current = queue.popleft()
            explored += 1
            if current == goal:
                break
            for nxt in self.grid.neighbours(current[0], current[1]):
                if nxt not in came_from:
                    came_from[nxt] = current
                    queue.append(nxt)

        path = self.make_path(came_from, start, goal)
        total = 0
        for r, c in path[1:]:
            total += int(self.grid.map[r][c])
        self.add_log("BFS", start, goal, path, total, explored, start_time)
        return path, total, explored

    def make_path(self, came_from, start, goal):
        if goal not in came_from:
            return []
        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = came_from[current]
        path.reverse()
        return path

    def add_log(self, algo, start, goal, path, total, explored, start_time):
        self.log.append({
            "Algorithm": algo,
            "Start": str(start),
            "Goal": str(goal),
            "PathLength": len(path),
            "TotalCost": total,
            "CellsExplored": explored,
            "TimeSeconds": round(time.time() - start_time, 6),
        })

    def analytics(self):
        return pd.DataFrame(self.log)


def main():
    grid = Grid()
    finder = Pathfinder(grid)

    print("Campus map:  # building, . path, ~ crowded, S stairs")
    grid.show()
    print()
    print("Places:", ", ".join(grid.places.keys()))
    print()

    start = grid.places["Main Gate"]
    goal = grid.places["Library"]

    print("Route 1: Main Gate -> Library (A*)")
    path, cost, explored = finder.astar(start, goal)
    grid.show(path)
    print("Path:", path)
    print("Total cost:", cost, "| Cells explored:", explored)
    print()

    print("Same route with BFS (for comparison)")
    path2, cost2, explored2 = finder.bfs(start, goal)
    print("Path:", path2)
    print("Total cost:", cost2, "| Cells explored:", explored2)
    print()

    print("Route 2: Hostel -> CS Block (A*)")
    path, cost, explored = finder.astar(grid.places["Hostel"], grid.places["CS Block"])
    grid.show(path)
    print("Total cost:", cost, "| Cells explored:", explored)
    print()

    # Dynamic re-routing: block a corridor cell on the first route
    print("Corridor at (0,5) closed. Re-planning Main Gate -> Library")
    grid.block_cell(0, 5)
    grid.add_congestion(5, 5)
    path, cost, explored = finder.astar(start, goal)
    grid.show(path)
    print("New path:", path)
    print("New total cost:", cost, "| Cells explored:", explored)
    print()

    print("Route analytics (Pandas):")
    df = finder.analytics()
    print(df.to_string(index=False))
    df.to_csv("route_log.csv", index=False)
    print()
    print("Saved route_log.csv")


if __name__ == "__main__":
    main()
