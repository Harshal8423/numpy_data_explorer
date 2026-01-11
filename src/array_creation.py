import numpy as np
import time

def create_arrays():
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.arange(10, 50, 10)
    arr3 = np.zeros((2, 3))
    arr4 = np.ones((3, 2))

    print("1D Array:", arr1)
    print("Range Array:", arr2)
    print("Zeros Array:\n", arr3)
    print("Ones Array:\n", arr4)



