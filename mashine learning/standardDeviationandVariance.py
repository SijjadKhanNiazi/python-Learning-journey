import numpy as np
speed = [1,5,10,15,20,25,30,35,40,45,50]
standardDev = np.std(speed)
var = np.var(speed)
print(f"standard deviation of speed is : {standardDev}\nvariance of speed is : {var}")