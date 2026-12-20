"""Dependency-free survey statistics for CSV data."""
import math
from collections import Counter

def sample_size(population=None, margin=.05, z=1.96, proportion=.5):
    if not 0 < margin < 1 or not 0 < proportion < 1 or z <= 0:
        raise ValueError('Invalid sampling parameters')
    n = z*z*proportion*(1-proportion)/margin**2
    if population is not None:
        if population < 1: raise ValueError('Population must be positive')
        n = n/(1+(n-1)/population)
    return math.ceil(n)

def frequencies(values):
    counts = Counter(str(v).strip() for v in values if v is not None and str(v).strip())
    total = sum(counts.values())
    return [{'value': k, 'count': v, 'percent': round(100*v/total,2)} for k,v in counts.most_common()]

def cross_tab(rows, a, b):
    return Counter((str(r[a]).strip(), str(r[b]).strip()) for r in rows if r.get(a) is not None and r.get(b) is not None and str(r[a]).strip() and str(r[b]).strip())
