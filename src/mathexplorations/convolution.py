from typing import List


def convolution(x: List[float], y: List[float]) -> List[float]:
    """
    Compute the discrete convolution of two sequences.

    Args:
        x: First sequence of numbers
        y: Second sequence of numbers

    Returns:
        The convolution of x and y
    """
    if not x or not y:
        return []

    # Length of the output convolution
    output_len = len(x) + len(y) - 1
    result = [0.0] * output_len

    # Compute convolution: result[n] = sum(x[m] * y[n - m])
    for n in range(output_len):
        for m in range(len(x)):
            if 0 <= n - m < len(y):
                result[n] += x[m] * y[n - m]

    return result
