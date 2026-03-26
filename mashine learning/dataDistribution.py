import numpy as np
import matplotlib.pyplot as plt
data = np.random.uniform(0,10,250)

plt.hist(data,10)
plt.show()