import matplotlib.pyplot as plt
import matplotlib.animation as animation
from PIL import Image
from agent import agent_navigate

# ===============================
# LOAD REAL CAMPUS MAP IMAGE
# ===============================
MAP_IMG = Image.open("ground_floor.png")

# ===============================
# WAYPOINTS (MANUALLY ALIGNED)
# (Pixel coordinates ON THE MAP)
# ===============================
WAYPOINTS = {
    "KP25 Gate": (700, 900),
    "Main Corridor": (700, 700),
    "Central Junction": (520, 620),
    "A Block Entry": (400, 550),
    "A005": (360, 520),
}

# ===============================
# WAYPOINT GRAPH (CONNECTIVITY)
# ===============================
GRAPH = {
    "KP25 Gate": ["Main Corridor"],
    "Main Corridor": ["KP25 Gate", "Central Junction"],
    "Central Junction": ["Main Corridor", "A Block Entry"],
    "A Block Entry": ["Central Junction", "A005"],
    "A005": ["A Block Entry"],
}

START = "KP25 Gate"
END = "A005"

# ===============================
# AGENTIC AI PATH
# ===============================
algo, path, directions = agent_navigate(GRAPH, START, END)

print("Agent selected:", algo)
for d in directions:
    print("-", d)

# ===============================
# ANIMATION SETUP
# ===============================
fig, ax = plt.subplots()
ax.imshow(MAP_IMG)
ax.axis("off")

path_x, path_y = [], []

line, = ax.plot([], [], "go-", linewidth=3, markersize=6)
start_dot, = ax.plot([], [], "bo", markersize=10)
end_dot, = ax.plot([], [], "ro", markersize=10)

sx, sy = WAYPOINTS[START]
ex, ey = WAYPOINTS[END]
start_dot.set_data([sx], [sy])
end_dot.set_data([ex], [ey])

def update(i):
    x, y = WAYPOINTS[path[i]]
    path_x.append(x)
    path_y.append(y)
    line.set_data(path_x, path_y)
    return line,

ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(path),
    interval=600,
    repeat=False
)

plt.show()
