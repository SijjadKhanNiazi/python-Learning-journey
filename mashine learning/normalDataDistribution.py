import numpy as np
import matplotlib.pyplot as plt

data = np.random.normal(1.0,5.0,100000)
plt.hist(data,100)
plt.show()