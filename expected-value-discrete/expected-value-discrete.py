import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    if not x or not p:
        raise ValueError (" input missing")
        
    e_x = 0
    for i in range(0, len(x)):
        e_x += x[i] * p[i]

    return e_x
    pass