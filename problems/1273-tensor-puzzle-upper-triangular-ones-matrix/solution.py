import torch

def triu_ones(n: int) -> torch.Tensor:
    """Upper-triangular ones matrix via comparisons (no torch.triu)."""
    # Your code here
    r = torch.arange(n)[:, None]
    c = torch.arange(n)[None, : ]
    
    return (r <= c).double()
