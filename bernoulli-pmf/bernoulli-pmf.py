import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = []
    for i in range(0, len(x)):
        if x[i] == 1:
            pmf.append(p)
        else:
            pmf.append(1 - p)

    res = {}
    res["pmf"] = pmf
    res["mean"] = p
    res["variance"] = p * (1 - p)

    return res 
    
    pass