# map_grid.py

GRID_WIDTH = 100
GRID_HEIGHT = 75


def create_grid():
    grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

    # MAIN VERTICAL CORRIDOR
    for y in range(20, 74):
        grid[y][50] = 1

    # HORIZONTAL A BLOCK CORRIDOR
    for x in range(15, 80):
        grid[60][x] = 1

    # Make sure intersection exists explicitly
    grid[60][50] = 1

    return grid


def grid_to_pixel(x, y):
    img_width = 1000
    img_height = 750

    px = int((x / GRID_WIDTH) * img_width)
    py = int((y / GRID_HEIGHT) * img_height)

    return px, py