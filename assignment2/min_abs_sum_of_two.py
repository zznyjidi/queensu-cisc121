def solution(A):
    setA = set(A)
    if 0 in setA:
        return 0
    
    sortedA = sorted(setA)
    if sortedA[-1] < 0:
        return abs(sortedA[-1] * 2)
    if sortedA[0] > 0:
        return sortedA[0] * 2
    
    min_abs = float('inf')
    for i in sortedA:
        for j in sortedA:
            min_abs = min(abs(i + j), min_abs)
    return min_abs
