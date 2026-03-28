from PIL import Image

# Load original image
img = Image.open("ground_floor1.jpg")

# Resize to 1000 x 750
resized_img = img.resize((1000, 750))

# Save new image
resized_img.save("ground_floor_resized1.jpg")

print("Image resized successfully!")