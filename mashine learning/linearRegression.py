import matplotlib.pyplot as plt
from scipy import stats

x = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
y = [30,40,50,60,65,68,70,76,77,80,50,90,92,97]

slope , intercept, r, p, std_err = stats.linregress(x,y)
print(r)
print(slope)
print(intercept)
print(std_err)
print(p)

def myfun(x):
    return slope*x + intercept

mymodel = list(map(myfun,x))
plt.scatter(x,y)
plt.plot(x,mymodel)
plt.show()

'''predicting future ---->  print(myfun(18))'''
#slope	The slope of the regression line.
#intercept	The point where the line crosses the y-axis.
#r	Correlation coefficient (how strong the relationship is).
#p	P-value (tests if the slope is significantly different from 0).
#std_err	Standard error of the slope (uncertainty in the slope estimate).