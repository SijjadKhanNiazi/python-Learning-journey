import matplotlib
matplotlib.use('Agg')

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
rows = 100
cols = 100

frames = 30  
images = []

for _ in range(frames):
    grid = np.random.randint(0, 256, size=(rows, cols, 3), dtype=np.uint8)
   
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow(grid)
    ax.axis('off')  
    plt.tight_layout(pad=0)

    fig.canvas.draw()

    buf = fig.canvas.buffer_rgba()
    width, height = fig.canvas.get_width_height()
    image = np.frombuffer(buf, dtype=np.uint8).reshape(height, width, 4)
    image_rgb = image[..., :3]  # Remove alpha channel (RGBA → RGB)
    images.append(Image.fromarray(image_rgb))

 
    plt.close(fig)

images[0].save("color_grid.gif", save_all=True, append_images=images[1:], duration=100, loop=0)

print("✅ GIF saved as color_grid.gif")