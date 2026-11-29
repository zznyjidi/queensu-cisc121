def solution(M, A):
    sol_count = 0
    num = set()
    num_start = 0
    for i, n in enumerate(A):
        while n in num:
            num.remove(A[num_start])
            num_start += 1
        num.add(n)
        sol_count += (i - num_start) + 1
    return min(sol_count, 1_000_000_000)
