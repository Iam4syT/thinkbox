from math import isfinite
from statistics import mean

def compare(actual, baseline, candidate):
    if not actual or len(actual) != len(baseline) or len(actual) != len(candidate):
        raise ValueError('Use non-empty, aligned series')
    if not all(isfinite(x) for series in (actual, baseline, candidate) for x in series):
        raise ValueError('Non-finite observation')
    gains = [abs(y-b) - abs(y-c) for y,b,c in zip(actual, baseline, candidate)]
    return mean(gains), min(gains), sum(g > 0 for g in gains)

if __name__ == '__main__':
    print(compare([10, 20, 30, 40], [8, 18, 28, 38], [10, 20, 30, 35]))
