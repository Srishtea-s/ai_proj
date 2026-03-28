import heapq
from collections import deque


# -------------------------
# BFS (Day Mode)
# -------------------------
def bfs(graph, start, goal):
    q = deque([[start]])
    visited = set()

    while q:
        path = q.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for n in graph.get(node, []):
                q.append(path + [n])

    return []


# -------------------------
# UCS (Night Mode)
# -------------------------
def ucs(graph, cost, start, goal):
    pq = [(0, [start])]
    visited = set()

    while pq:
        c, path = heapq.heappop(pq)
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for n in graph.get(node, []):
                w = cost.get((node, n), cost.get((n, node), 1))
                heapq.heappush(pq, (c + w, path + [n]))

    return []


# -------------------------
# A* (Safety Mode)
# -------------------------
def astar(graph, cost, nodes, start, goal):

    def h(a, b):
        x1, y1 = nodes[a]
        x2, y2 = nodes[b]
        return abs(x1 - x2) + abs(y1 - y2)

    pq = [(0, [start])]
    visited = set()

    while pq:
        f, path = heapq.heappop(pq)
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for n in graph.get(node, []):
                g = cost.get((node, n), cost.get((n, node), 1))
                heapq.heappush(pq, (g + h(n, goal), path + [n]))

    return []


# -------------------------
# SMART DIRECTIONS (RECTANGLE BASED)
# -------------------------
def smart_directions(path, nodes):

    directions = []

    if len(path) < 2:
        return directions

    # -------- LABEL MAP --------
    LABEL_MAP = {
        "Top1": "A015",
        "Top2": "A014",
        "Top3": "Lift6",
        "Top4": "A-B Junction",
        "Top Left": "Washroom Gents",

        "Left1": "A009",
        "Left2": "A007",
        "Left3": "A006",
        "Bottom Left": "Washroom Ladies",

        "Bottom1": "Stairs",
        "Bottom2": "A005",
        "Bottom3": "A004",
        "Bottom4": "A003",
        "Bottom5": "A002",
        "Bottom6": "A001",

        "Right1": "Lift1",
        "Right2": "A017",
        "Right3": "A016",
        "Top Right": "Main Junction",
    }

    def label(node):
        return LABEL_MAP.get(node, node)

    # -------- ABSOLUTE DIRECTION --------
    def get_dir(p1, p2):
        x1, y1 = nodes[p1]
        x2, y2 = nodes[p2]

        dx = x2 - x1
        dy = y2 - y1

        if abs(dx) > abs(dy):
            return "E" if dx > 0 else "W"
        else:
            return "S" if dy > 0 else "N"

    # -------- RELATIVE TURN --------
    def get_turn(prev, curr):
        dirs = ["N", "E", "S", "W"]
        i1 = dirs.index(prev)
        i2 = dirs.index(curr)

        if i2 == i1:
            return "straight"
        elif i2 == (i1 + 1) % 4:
            return "right"
        elif i2 == (i1 - 1) % 4:
            return "left"
        else:
            return "back"

    # -------- START --------
    prev_dir = get_dir(path[0], path[1])
    directions.append(f"Go straight from {label(path[0])} to {label(path[1])}")

    # -------- MAIN LOOP --------
    for i in range(1, len(path) - 1):
        curr = path[i]
        nxt = path[i + 1]

        curr_dir = get_dir(curr, nxt)
        turn = get_turn(prev_dir, curr_dir)

        if turn == "left":
            directions.append(f"Turn left at {label(curr)}")
        elif turn == "right":
            directions.append(f"Turn right at {label(curr)}")
        elif turn == "straight":
            # optional: skip spam or keep
            pass

        prev_dir = curr_dir

    # -------- DESTINATION --------
    directions.append(f"Continue straight to {label(path[-1])}")
    directions.append("You have reached your destination")

    return directions


# -------------------------
# AGENT
# -------------------------
def agent_navigate(graph, nodes, start, goal, mode):

    cost = {}

    bottom_nodes = [
        "Bottom1", "Bottom2", "Bottom3",
        "Bottom4", "Bottom5", "Bottom6"
    ]

    for node in graph:
        for neighbor in graph[node]:

            if mode == "Night":
                cost[(node, neighbor)] = 15 if node in bottom_nodes or neighbor in bottom_nodes else 1

            elif mode == "Safety":
                cost[(node, neighbor)] = 30 if node in bottom_nodes or neighbor in bottom_nodes else 1

            else:
                cost[(node, neighbor)] = 1

    # -------- SELECT ALGO --------
    if mode == "Day":
        algo = "BFS"
        path = bfs(graph, start, goal)

    elif mode == "Night":
        algo = "UCS"
        path = ucs(graph, cost, start, goal)

    else:
        algo = "A*"
        path = astar(graph, cost, nodes, start, goal)

    if not path:
        return algo, [], []

    directions = smart_directions(path, nodes)

    return algo, path, directions