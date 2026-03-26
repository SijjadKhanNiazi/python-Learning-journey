import numpy as np
from scipy import stats
speed = [1,5,7,3,9,1,12,12,12,11,6,20]
mean = np.mean(speed)
median = np.median(speed)
mode = stats.mode(speed)

print(f"mean of speed = {mean} \nmedian of speed is : {median}\nmode of speed is : {mode} ")