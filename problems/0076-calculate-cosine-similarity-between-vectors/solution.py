import torch
import torch.nn.functional as F

def cosine_similarity(v1: torch.Tensor, v2: torch.Tensor) -> float:
    """
    Calculate the cosine similarity of two vectors using PyTorch.
    Args:
        v1 (torch.Tensor): 1D tensor representing the first vector.
        v2 (torch.Tensor): 1D tensor representing the second vector.
    Returns:
        float: The cosine similarity of the two vectors.
    """

    mag_v1 = torch.sqrt(sum([i * i for i in v1]))
    mag_v2 = torch.sqrt(sum([i * i for i in v2]))
    x = torch.dot(v1, v2) / (mag_v1 * mag_v2)

    return x.item()