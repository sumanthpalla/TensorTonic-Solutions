import numpy as np

def leaky_relu(x, alpha=0.01):
    """
    Vectorized Leaky ReLU implementation.
    """
    # Write code here
    # replace x with alpha*x where x < 0
    x = np.array(x)
    leaky_relu_x = np.where(x < 0, alpha * x, x)
    return leaky_relu_x
    pass