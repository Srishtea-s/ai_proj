import matplotlib.pyplot as plt
from PIL import Image

img = Image.open("ground_floor_resized.png")

fig, ax = plt.subplots()
ax.imshow(img)

def onclick(event):
    if event.xdata and event.ydata:
        print(f"Pixel clicked: ({int(event.xdata)}, {int(event.ydata)})")
        ax.plot(event.xdata, event.ydata, 'ro')
        fig.canvas.draw()

fig.canvas.mpl_connect('button_press_event', onclick)

plt.title("Click to get pixel coordinates")
plt.show()