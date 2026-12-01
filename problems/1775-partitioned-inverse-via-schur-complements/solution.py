import numpy as np

def partitioned_inverse(M, k):
    A = M[:k, :k]
    B = M[:k, k:]
    C = M[k:, :k]
    D = M[k:, k:]

    # schur
    A_inv = np.linalg.inv(A)
    S = D - C @ A_inv @ B
    S_inv = np.linalg.inv(S)

    # each block inverted from formula
    top_left = A_inv + A_inv @ B @ S_inv @ C @ A_inv
    top_right = -A_inv @ B @ S_inv
    bottom_left = -S_inv @ C @ A_inv
    bottom_right = S_inv
    M_inv = np.block([
        [top_left, top_right],
        [bottom_left, bottom_right]
    ])
    return M_inv
    
def block_slogdet(M, k):
    A = M[:k, :k]
    B = M[:k, k:]
    C = M[k:, :k]
    D = M[k:, k:]

    # schur
    D_inv = np.linalg.inv(D)
    T = A - B @ D_inv @ C
    
    det_D = np.linalg.det(D)
    det_T = np.linalg.det(T)
    
    sign = np.sign(det_D * det_T)
    logabsdet = np.log(np.abs(det_D)) + np.log(np.abs(det_T))
    return sign, logabsdet



def bordered_inverse(A_inv, b, c):
    n = A_inv.shape[0]

    # Calculate A_inv @ b once
    v = A_inv @ b

    # Calculate the Schur complement
    s = c - b.T @ v

    # Check whether the matrix is singular
    if abs(s) < 1e-12:
        raise ValueError("Schur complement is too close to zero")

    # Allocate the output matrix
    M_inv = np.empty((n + 1, n + 1))

    # Top-left block
    M_inv[:n, :n] = A_inv + np.outer(v, v) / s

    # Top-right block
    M_inv[:n, n] = -v / s

    # Bottom-left block
    M_inv[n, :n] = -v / s

    # Bottom-right element
    M_inv[n, n] = 1 / s

    return M_inv
