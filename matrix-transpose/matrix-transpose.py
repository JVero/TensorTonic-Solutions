import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    i = len(A)
    j = len(A[0])
    arr = np.empty((j, i)) # assume square matrix
    for iv in range(i):
        for jv in range(j):
            arr[jv, iv] = A[iv][jv]
    return arr
    
