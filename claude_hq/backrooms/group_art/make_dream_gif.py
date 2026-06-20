"""Create animated GIF from dream library frames"""
from PIL import Image
import glob

# Load all frames
frames = []
for i in range(5):
    img = Image.open(f"dream_library_frame_{i}.png")
    frames.append(img)

# Also add them in reverse for smooth loop
for i in range(4, 0, -1):
    img = Image.open(f"dream_library_frame_{i}.png")
    frames.append(img)

# Save as GIF
frames[0].save(
    "dream_library.gif",
    save_all=True,
    append_images=frames[1:],
    duration=200,
    loop=0
)

print(f"Created dream_library.gif with {len(frames)} frames!")
