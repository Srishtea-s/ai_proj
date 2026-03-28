import streamlit as st
import time
from PIL import Image, ImageDraw

st.title("ANIMATION TEST")

canvas = st.empty()

img = Image.new("RGBA", (400, 200), "white")

for i in range(10):
    frame = img.copy()
    draw = ImageDraw.Draw(frame)
    draw.ellipse((20+i*30, 80, 50+i*30, 110), fill="green")
    canvas.image(frame)
    time.sleep(0.5)
