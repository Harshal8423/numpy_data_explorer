import numpy as np
import os

def save_load():
    # Create directory if it does not exist
    os.makedirs("data/raw", exist_ok=True)

    arr = np.array([100, 200, 300])

    # Save array
    np.save("data/raw/sample_data.npy", arr)

    # Load array
    loaded = np.load("data/raw/sample_data.npy")

    print("Loaded Array:", loaded)
