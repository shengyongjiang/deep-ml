import torch

def diff(a: torch.Tensor) -> torch.Tensor:
    """First-order difference; out[0]=a[0], out[i]=a[i]-a[i-1] (no torch.diff)."""
    # Your code here
    b = torch.cat([torch.zeros(1, dtype=a.dtype),a[:-1]])
    return a-b
