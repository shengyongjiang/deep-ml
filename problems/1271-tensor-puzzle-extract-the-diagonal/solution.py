import torch

def diag(A: torch.Tensor) -> torch.Tensor:
    """Extract the main diagonal of square A without torch.diag."""
    # Your code here
    idx = torch.arange(A.shape[0])
    return A[idx,idx]
    
