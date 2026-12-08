import numpy as np

def woodbury_solve(sigma_diag, X, B):
    inv_sigma = 1.0 / sigma_diag
    I = np.identity(X.shape[1])
    inv_sigma_X = inv_sigma[:, None] * X
    schur = I + X.T @ inv_sigma_X
    if B.ndim == 1:
        inv_sigma_B = inv_sigma * B
    else:
        inv_sigma_B = inv_sigma[:, None] * B
    full_inv = inv_sigma_B - inv_sigma_X @ np.linalg.inv(schur) @ X.T @ inv_sigma_B
    return full_inv

def sherman_morrison(A_inv, u, v):
    det = 1 + v.T @ A_inv @ u
    if det == 0:
        raise ValueError
    numerator = A_inv @ np.outer(u, v.T) @ A_inv
    return A_inv - numerator/det


def logdet_rank_one_update(logdet_A, A_inv, u, v):
    det = 1 + v.T @ A_inv @ u
    if det <= 0:
        raise ValueError
    return logdet_A + np.log(det)
