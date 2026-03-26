import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42) # for reproducibility
x = np.random.rand(50) * 10
y = 2 * x + np.random.randn(50) * 5 # y = 2x + noise

plt.figure(figsize=(7, 5))
plt.scatter(x, y, color='red', marker='o', alpha=0.7, label='Data Points')
plt.title("Scatter Plot of X vs Y")
plt.xlabel("X Value")
plt.ylabel("Y Value")
plt.legend()
plt.grid(True)
plt.show()