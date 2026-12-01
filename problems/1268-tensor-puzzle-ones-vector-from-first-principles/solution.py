import torch
import numpy as np

def ones(n: int) -> torch.Tensor:
    """Return a length-n float vector of ones without calling torch.ones."""
    # Your code here
    return torch.arange(n) * 0 + 1.0
        
    
