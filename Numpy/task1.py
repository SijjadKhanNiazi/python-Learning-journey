import numpy as np
data2 = np.array([[1,2,3],[4,5,6]])
print(data2[0,1])
print(data2[0, :])
print(data2[: , 2])

arr_a = np.array([1,2,3])
arr_b = np.array([10,20,30])

print(f"Sum : {arr_a + arr_b}")
print(f"multiplay : {arr_a * arr_b}")
arr_a *= 5

print(f"after multiplying by 5 result : {arr_a}")

#converting list to numpy arry
arr = [1,2,3]
arr = np.array(arr)

print(type(arr))