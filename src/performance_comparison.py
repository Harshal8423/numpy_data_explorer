import numpy as np
import time

def compare_performance():
    py_list = list(range(1000000))
    start = time.time()
    py_list = [x * 2 for x in py_list]
    print("Python List Time:", time.time() - start)

    np_arr = np.arange(1000000)
    start = time.time()
    np_arr = np_arr * 2
    print("NumPy Array Time:", time.time() - start)
