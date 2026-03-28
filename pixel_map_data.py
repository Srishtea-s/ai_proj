# pixel_map_data.py

# -----------------------------
# NODE COORDINATES (PIXELS)
# -----------------------------

NODES = {

    # Entrance path
    "Main Gate": (473, 702),
    "Corridor Start": (476, 623),
    "Corridor Junction": (476, 588),
    "Main Junction": (478, 421),
    "A-B Junction": (189, 420),

    # RIGHT SIDE (vertical)
    "Right1": (478, 563),
    "Right2": (478, 508),
    "Right3": (479, 485),
    "Top Right": (478, 421),

    # TOP SIDE (horizontal)
    "Top1": (418, 421),
    "Top2": (377, 421),
    "Top3": (335, 421),
    "Top4": (189, 420),
    "Top Left": (97, 421),

    # LEFT SIDE (vertical)
    "Left1": (97, 459),
    "Left2": (95, 496),
    "Left3": (95, 560),
    "Bottom Left": (98, 589),

    # BOTTOM SIDE (penalized at night)
    "Bottom1": (193, 587),
    "Bottom2": (237, 587),
    "Bottom3": (323, 586),
    "Bottom4": (365, 587),
    "Bottom5": (395, 587),
    "Bottom6": (430, 592),

    # LIFTS
    "Lift1": (478, 563),
    "Lift6": (335, 421),

    # CLASSROOMS
    "A001": (430, 592),
    "A002": (395, 587),
    "A003": (365, 587),
    "A004": (323, 586),
    "A005": (237, 587),

    "A006": (95, 560),
    "A007": (95, 496),
    "A009": (97, 459),

    "A011": (115, 421),
    "A012": (159, 423),
    "A013": (141, 422),

    "A014": (377, 421),
    "A015": (418, 421),

    "A016": (479, 485),
    "A017": (478, 508),
}

# -----------------------------
# GRAPH STRUCTURE (RECTANGLE LOOP)
# -----------------------------

GRAPH = {

    # Entrance
    "Main Gate": ["Corridor Start"],
    "Corridor Start": ["Main Gate", "Corridor Junction"],
    "Corridor Junction": ["Corridor Start", "Right1", "Bottom6"],

    # RIGHT SIDE
    "Right1": ["Corridor Junction", "Right2", "Lift1"],
    "Right2": ["Right1", "Right3", "A017"],
    "Right3": ["Right2", "Top Right", "A016"],
    "Top Right": ["Right3", "Top1"],

    # TOP SIDE
    "Top1": ["Top Right", "Top2", "A015"],
    "Top2": ["Top1", "Top3", "A014"],
    "Top3": ["Top2", "Top4", "Lift6"],
    "Top4": ["Top3", "Top Left", "A-B Junction"],
    "Top Left": ["Top4", "Left1", "A011", "A012", "A013"],

    # LEFT SIDE
    "Left1": ["Top Left", "Left2", "A009"],
    "Left2": ["Left1", "Left3", "A007"],
    "Left3": ["Left2", "Bottom Left", "A006"],
    "Bottom Left": ["Left3", "Bottom1"],

    # BOTTOM SIDE
    "Bottom1": ["Bottom Left", "Bottom2"],
    "Bottom2": ["Bottom1", "Bottom3", "A005"],
    "Bottom3": ["Bottom2", "Bottom4", "A004"],
    "Bottom4": ["Bottom3", "Bottom5", "A003"],
    "Bottom5": ["Bottom4", "Bottom6", "A002"],
    "Bottom6": ["Bottom5", "Corridor Junction", "A001"],

    # Classroom reverse connections
    "A001": ["Bottom6"],
    "A002": ["Bottom5"],
    "A003": ["Bottom4"],
    "A004": ["Bottom3"],
    "A005": ["Bottom2"],
    "A006": ["Left3"],
    "A007": ["Left2"],
    "A009": ["Left1"],
    "A011": ["Top Left"],
    "A012": ["Top Left"],
    "A013": ["Top Left"],
    "A014": ["Top2"],
    "A015": ["Top1"],
    "A016": ["Right3"],
    "A017": ["Right2"],
    "Lift1": ["Right1"],
    "Lift6": ["Top3"],
    "Main Junction": ["Top Right"],
    "A-B Junction": ["Top4"],
}