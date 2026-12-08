import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    N = len(A)
    M = len(A[0])

    Output =  np.zeros((M, N))
    for i in range(N):
        for j in range(M):
            Output[j][i] = A[i][j]
            
    return Output

    
    pass
