
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """

    x = sum(v[i] * L[i] for i in range(len(v)))
    y = sum(L[i] ** 2 for i in range(len(L)))

    m = x / y

    return [m * i for i in L]
