An integer M and a non-empty array A consisting of N non-negative integers are given. All integers in array A are less than or equal to M.

A pair of integers (P, Q), such that 0 ≤ P ≤ Q < N, is called a slice of array A. The slice consists of the elements A[P], A[P + 1], ..., A[Q]. A distinct slice is a slice consisting of only unique numbers. That is, no individual number occurs more than once in the slice.

For example, consider integer M = 6 and array A such that:
A[0] = 3
A[1] = 4
A[2] = 5
A[3] = 5
A[4] = 2

There are exactly nine distinct slices: (0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2), (3, 3), (3, 4) and (4, 4).

The goal is to calculate the number of distinct slices.

Write a function:

    def solution(M, A)

that, given an integer M and a non-empty array A consisting of N integers, returns the number of distinct slices.

If the number of distinct slices is greater than 1,000,000,000, the function should return 1,000,000,000.

For example, given integer M = 6 and array A such that:
A[0] = 3
A[1] = 4
A[2] = 5
A[3] = 5
A[4] = 2

the function should return 9, as explained above.

Write an efficient algorithm for the following assumptions:

        N is an integer within the range [1..100,000];
        M is an integer within the range [0..100,000];
        each element of array A is an integer within the range [0..M].

```python
def solution(M, A):
    sol_count = 0
    num = set()
    num_start = 0
    for i, n in enumerate(A):
        if n in num:
            num_start = i
            num.clear()
        num.add(n)
        sol_count += (i - num_start) + 1
    return min(sol_count, 1_000_000_000)
```

is there anything missing?

---

Yes—there is a bug in how duplicates are handled, which causes it to miss valid distinct slices.

### The Bug: Jumping `num_start` to `i` and Clearing the Set

Suppose `A = [3, 4, 5, 3]`:

- **`i = 0, n = 3`**: `num = {3}`, `num_start = 0`, adds `1` slice: `(0, 0)`.
- **`i = 1, n = 4`**: `num = {3, 4}`, `num_start = 0`, adds `2` slices: `(0, 1), (1, 1)`.
- **`i = 2, n = 5`**: `num = {3, 4, 5}`, `num_start = 0`, adds `3` slices: `(0, 2), (1, 2), (2, 2)`.
- **`i = 3, n = 3`**: `3` is already in `num`.
- Your code sets `num_start = 3` and clears `num`, leaving only `(3, 3)` ending at index `3`.
- However, **`[4, 5, 3]`** (slice `(1, 3)`) and **`[5, 3]`** (slice `(2, 3)`) are also distinct slices ending at index `3`. Jumping `num_start` to `3` drops them.

### The Fix: Advance `num_start` Past the Previous Occurrence

When `A[i]` is already inside the current window `[num_start, i - 1]`, you only need to advance `num_start` until the duplicate `A[i]` is removed from the window—not jump all the way to `i` or wipe out elements like `4` and `5` that don't conflict with `A[i]`.

```python
def solution(M, A):
    sol_count = 0
    seen = set()
    left = 0

    for right, val in enumerate(A):
        while val in seen:
            seen.remove(A[left])
            left += 1
        seen.add(val)
        sol_count += right - left + 1
        if sol_count >= 1_000_000_000:
            return 1_000_000_000

    return sol_count

```

### Why This Works and Complexity

- **Counting slices ending at `right`:** Once `left` is moved to the smallest index such that `A[left..right]` has no duplicates, every starting point `p` in `left..right` forms a valid distinct slice `(p, right)`. That gives `right - left + 1` new slices.
- **Time complexity:** Even with the inner `while` loop, `left` only moves forward from `0` to `N - 1` across the entire run, so each element is added and removed at most once—**O(N)** time.
- **Space complexity:** At most `min(N, M + 1)` elements are stored in `seen` at any time—**O(min(N, M))** auxiliary space (note that `M` isn't even needed for a `set`, though a boolean array of size `M + 1` is a common alternative).
