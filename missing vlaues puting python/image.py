import numpy as np
import matplotlib.pyplot as plt
rows = 10
cols = 10
grid = np.random.randint(0,1, size=(rows, cols, 3), dtype=np.uint8)
plt.imshow(grid)
plt.title("Random RGB Grid (0–255)")
plt.axis('off')  
plt.show()
