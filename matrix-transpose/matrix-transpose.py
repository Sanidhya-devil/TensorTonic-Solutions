import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here

    arr = np.asarray(A)

    if arr.size == 0:
        return np.empty(arr.shape[::-1], dtype = arr.dtype)

    if arr.ndim ==1:
        return arr.copy()

    rows , cols = arr.shape
    results  = np.zeros((cols, rows), dtype = arr.dtype)
    for i in range(rows):
        for j in range(cols):
            results[j,i] = arr[i,j]
    return results
    
