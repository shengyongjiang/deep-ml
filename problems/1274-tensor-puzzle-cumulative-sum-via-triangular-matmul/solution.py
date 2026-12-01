import torch

def cumsum(a: torch.Tensor) -> torch.Tensor:
    """Prefix sums via lower-triangular matmul (no torch.cumsum)."""
    # Your code here
    n = a.shape[0]
    r = torch.arange(n)[:, None]
    c = torch.arange(n)[None, :]

    m = (r >= c).float()

    return m@a
    
