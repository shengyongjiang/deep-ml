import torch

def diag(A: torch.Tensor) -> torch.Tensor:
    """Extract the main diagonal of square A without torch.diag."""
    # Your code here
    result = []
    i=0
    for _ in A: 
        result.append(A[i][i].item())
        i += 1
    return torch.tensor(result)
