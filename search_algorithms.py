# search_algorithms.py

import heapq
from collections import deque

# Directions: up, down, left, right
DIRECTIONS = [(0,1),(0,-1),(1,0),(-1,0)]


def get_neighbors(grid, node):
    x, y = node
    neighbors = []
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
            if grid[ny][nx] != 0:  # not wall
                neighbors.append((nx, ny))
    return neighbors


# ------------------ BFS ------------------

def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited:
                visited[neighbor] = current
                queue.append(neighbor)

    return reconstruct_path(visited, start, goal)


# ------------------ UCS (Dijkstra) ------------------

def ucs(grid, start, goal):
    pq = [(0, start)]
    visited = {start: None}
    cost = {start: 0}

    while pq:
        current_cost, current = heapq.heappop(pq)

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            new_cost = current_cost + 1  # uniform cost

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                visited[neighbor] = current
                heapq.heappush(pq, (new_cost, neighbor))

    return reconstruct_path(visited, start, goal)


# ------------------ A* ------------------

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan distance


def astar(grid, start, goal):
    pq = [(0, start)]
    visited = {start: None}
    g_cost = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):
            new_cost = g_cost[current] + 1

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f_cost = new_cost + heuristic(neighbor, goal)
                visited[neighbor] = current
                heapq.heappush(pq, (f_cost, neighbor))

    return reconstruct_path(visited, start, goal)


# ------------------ Path Reconstruction ------------------

def reconstruct_path(visited, start, goal):
    path = []
    current = goal

    if current not in visited:
        return []

    while current:
        path.append(current)
        current = visited[current]

    path.reverse()
    return path