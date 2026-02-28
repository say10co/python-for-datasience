import numpy as np
from PIL import Image
import os


def ft_load(path: str) -> np.ndarray:
    try:
        if not os.path.exists(path):
            raise AssertionError("File not found:", path)
        if not path.lower().endswith(("jpg", "jpeg")):
            raise AssertionError("Only jpg and jpeg formats are supported.")
        img = Image.open(path)
        print(
            f"The shape of Image is: {img.size[1]},{img.size[0]}, {img.layers}"
            )
        return np.array(img)
    except AssertionError as error:
        print("Error:", error)
        return []
