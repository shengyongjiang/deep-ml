import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    result = 0.0
    for i in a:
        result +=i
    
    return result
