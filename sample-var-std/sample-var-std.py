import numpy as np
import math 
def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    res = {}
    if  not x:
         raise ValueError(" Input missing")
    s = 0
    n = len(x)
    for  num in x:
        s += num
    mean = s / n
    s=0
    for num in x:
        s  += ( num - mean) ** 2

    var  = s / (n - 1)
    res["variance"] = var 
    res["standard_deviation"] = math.sqrt(var)

    return res 
    pass