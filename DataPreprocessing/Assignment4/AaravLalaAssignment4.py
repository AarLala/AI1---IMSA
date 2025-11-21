import numpy as np

arr1 = np.arange(10)
arr2 = np.arange(1, 10).reshape(3, 3)
arr3 = np.random.rand(10)

A = np.array([[1, 2, 3], [4, 5, 6]])
print(A.ndim)
print(A.shape)
print(A.size)
print(A.dtype)

zeros_arr = np.zeros((2, 5))
ones_arr = np.ones((3, 3))

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(np.dot(x, y))
