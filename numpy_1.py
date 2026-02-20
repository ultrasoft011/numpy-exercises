# The main data type that NumPy works on are arrays. Arrays are similar to lists and can actually be created from them.

import numpy as np

my_list = [0,1,2,3,4,5]
array = np.array(my_list)
array_1 = np.arange(3, 20, 2)

print(my_list)
print(array + 2)
print(array_1)

# np.linspace(start, stop, num=50, endpoint=True, …)
# Use when you want a specific number of evenly spaced values between two endpoints.

x = np.linspace(0, 1, 5)
print(x)

# Use these to initialize arrays (common in ML, simulations, dynamic programming, etc.).
z = np.zeros(5)
print(z)

Z = np.zeros((3, 4))
O = np.ones((2, 3))
print(Z)
print(O)