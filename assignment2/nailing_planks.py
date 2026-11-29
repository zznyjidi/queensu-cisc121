def solution(A, B, C):
    planks = set(zip(A, B))
    for i, nail in enumerate(C):
        for plank in planks.copy():
            if plank[0] <= nail <= plank[1]:
                planks.remove(plank)
        if not planks:
            return i + 1
    return -1
