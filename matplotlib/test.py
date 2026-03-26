import matplotlib.pyplot as plt
import numpy as np # Often used with Matplotlib

x = np.linspace(0, 10, 100) # 100 points between 0 and 10
y = np.sin(x)

plt.figure(figsize=(8, 4)) # Optional: set figure size
plt.plot(x, y, color='blue', linestyle='--', label='sin(x)')
plt.title("Sine Wave")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend() # Show the label defined in plot()
plt.grid(True) # Add a grid
plt.show() # Display the plot