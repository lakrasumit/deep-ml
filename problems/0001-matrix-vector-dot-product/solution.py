import torch

def matrix_dot_vector(a, b) -> torch.Tensor:
    """
    Compute the product of matrix `a` and vector `b` using PyTorch.
    Inputs can be Python lists, NumPy arrays, or torch Tensors.
    Returns a 1-D tensor of length m, or tensor(-1) if dimensions mismatch.
    """

    a = torch.as_tensor(a)
    b = torch.as_tensor(b)

    if a.ndim != 2 or b.ndim != 1:
        return torch.tensor(-1)

    if a.shape[1] != b.shape[0]:
        return torch.tensor(-1)
    else:
        return torch.matmul(a, b)
