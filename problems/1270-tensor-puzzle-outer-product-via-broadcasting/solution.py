import torch

def outer(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """Outer product a_i * b_j via broadcasting (no torch.outer)."""
    # Your code here
    result = [] 
    for m in a:
        row=[]

        for n in b:
            row.append(m.item()*n.item()+ 0.0) 

        result.append(row)

    return torch.tensor(result)
