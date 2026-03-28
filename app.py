import streamlit as st
import matplotlib.pyplot as plt
import time
from PIL import Image
import pyttsx3

from pixel_map_data import NODES, GRAPH
from agent import agent_navigate


# -------------------------
# VOICE FUNCTION
# -------------------------
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()


# -------------------------
# UI SETUP
# -------------------------
st.set_page_config(layout="wide")
st.title("🧭 Campus 25 - Agentic AI Navigation")

mode = st.radio("Mode", ["Day", "Night", "Safety"])

DISPLAY_LOCATIONS = [
    "Main Gate",
    "Corridor Junction",
    "Main Junction",
    "A-B Junction",
    "Lift1",
    "Lift6",
    "A001", "A002", "A003", "A004", "A005",
    "A006", "A007", "A009",
    "A011", "A012", "A013",
    "A014", "A015",
    "A016", "A017"
]

start = st.selectbox("Start Location", DISPLAY_LOCATIONS)
goal = st.selectbox("Destination", DISPLAY_LOCATIONS)


# -------------------------
# NAVIGATION BUTTON
# -------------------------
if st.button("Navigate"):

    algo, path, directions = agent_navigate(
        GRAPH, NODES, start, goal, mode
    )

    if not path:
        st.error("No path found.")
    else:
        st.success(f"Algorithm Used: {algo}")

        # Load map
        img = Image.open("ground_floor_resized.png")

        fig, ax = plt.subplots(figsize=(10, 7.5))
        ax.imshow(img)
        ax.axis("off")

        placeholder = st.empty()

        # -------------------------
        # ANIMATION (RED DOT PATH)
        # -------------------------
        for node in path:
            x, y = NODES[node]
            ax.scatter(x, y, color='red', s=40)
            placeholder.pyplot(fig)
            time.sleep(0.25)

        # -------------------------
        # START & END MARKERS
        # -------------------------
        sx, sy = NODES[start]
        gx, gy = NODES[goal]

        ax.scatter(sx, sy, color='green', s=120, label='Start')
        ax.scatter(gx, gy, color='blue', s=120, label='Destination')

        ax.legend()
        placeholder.pyplot(fig)

        # -------------------------
        # DIRECTIONS + VOICE
        # -------------------------
        st.subheader("📍 Directions")

        full_text = ""

        for d in directions:
            st.write("➡️", d)
            full_text += d + ". "

        # Speak directions
        speak(full_text)