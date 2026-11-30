def solution(A):
    A.sort(reverse=True)
    N = len(A)

    sol_count = 0
    for i1, side1 in enumerate(A):
        for i2, side2 in enumerate(A[i1+1:], i1+1):
            target = side1 - side2
            for i3 in range(N-1, i2-1, -1):
                if A[i3] > target:
                    break
            local_count = i3 - i2
            sol_count += local_count
            if local_count <= 1:
                break
    return sol_count
