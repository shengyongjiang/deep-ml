import torch

def eye(n: int) -> torch.Tensor:
    """n x n identity via comparisons (no torch.eye)."""
    # Your code here
    r = torch.arange(n)[ : ,None]
    c = torch.arange(n)[None, : ]
    return (r == c).double()
