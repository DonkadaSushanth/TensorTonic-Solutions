import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    arr = np.asarray(x, dtype = float)
    e_pos = np.exp(np.asarray(arr))
    e_neg = np.exp(np.asarray(-arr))
    return (e_pos-e_neg)/(e_pos+e_neg)