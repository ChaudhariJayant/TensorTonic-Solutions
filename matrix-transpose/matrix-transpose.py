import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    rows , cols = len(A), len(A[0])
    res = [[0] * rows for _ in range(cols)]

    for r in range(rows):
        for c in range(cols):
            res[c][r] = A[r][c]

    return res
    pass
    