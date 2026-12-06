import numpy as np

def reshape_matrix(matrix, new_shape):
    try:
        return np.array(matrix).reshape(new_shape).tolist()
    except ValueError:
        return []