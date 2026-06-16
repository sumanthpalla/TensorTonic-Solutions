import numpy as np
import math

def gelu(x):
    """
    Compute the Gaussian Error Linear Unit (exact version using erf).
    x: list or np.ndarray
    Return: np.ndarray of same shape (dtype=float)
    """
    # Write code here
    x = np.array(x)
    shape = x.shape
    x = x.reshape(-1) # flattens the array
    gelu_x = [(value/2)*(1 + math.erf(value/(2**0.5))) for value in x]
    gelu_x = np.array(gelu_x).reshape(shape)
    return gelu_x
    pass
