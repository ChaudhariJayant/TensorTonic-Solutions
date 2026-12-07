from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    if  not x:
        raise ValueError("input missing")
    res = {}
    res["mean"] = np.mean(x)
    res["median"] = np.median(x)
    
    counts = Counter(x)
    max_c  = max(counts.values())
    res["mode"] = min([ val  for val, count in counts.items() if count == max_c ])
    
    return res
    