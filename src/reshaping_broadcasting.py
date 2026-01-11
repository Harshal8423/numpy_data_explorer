import numpy as np

def reshape_broadcast():
    arr = np.arange(1, 13)
    reshaped = arr.reshape(3, 4)

    print("Reshaped Array:\n", reshaped)

    print("Broadcasting Result:\n", reshaped + 10)
