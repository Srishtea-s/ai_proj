# map_data.py

NODES = {
    "KP25 Gate": (0, 0),

    # Main vertical corridor
    "Main Junction": (0, 4),

    # Two parallel corridors (like your PDF)
    "Front Corridor": (4, 4),
    "Inner Corridor": (2, 6),

    # A Block
    "A Block Entry": (7, 4),
    "A001": (9, 5),
    "A003": (9, 4),
    "A005": (9, 3),
}

GRAPH = {
    "KP25 Gate": ["Main Junction"],
    "Main Junction": ["KP25 Gate", "Front Corridor", "Inner Corridor"],
    "Front Corridor": ["Main Junction", "A Block Entry"],
    "Inner Corridor": ["Main Junction", "A Block Entry"],
    "A Block Entry": ["Front Corridor", "Inner Corridor", "A001", "A003", "A005"],
    "A001": ["A Block Entry"],
    "A003": ["A Block Entry"],
    "A005": ["A Block Entry"],
}

# Cost map (used by UCS / A*)
EDGE_COST = {
    ("Front Corridor", "A Block Entry"): 6,   # crowded / unsafe at night
    ("Inner Corridor", "A Block Entry"): 2,   # safer
}
