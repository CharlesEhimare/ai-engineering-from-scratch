import statistics, time
import numpy as np

# Exercise 2: median in pure Python
def median(values):
    s = sorted(values)                    # sorted() makes a copy, input unchanged
    n, mid = len(s), len(s) // 2
    if n == 0:
        raise ValueError("median of empty list")
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2

for case in ([3, 1, 2], [4, 1, 3, 2], [7]):
    assert median(case) == statistics.median(case)
    print(f"median({case}) = {median(case)}  matches statistics.median")

# Exercise 4: matrix x vector, pure Python vs NumPy
def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]

def best_time(fn, *args, repeat=5):
    times = []
    for _ in range(repeat):
        t = time.perf_counter(); fn(*args); times.append(time.perf_counter() - t)
    return min(times)

print(f"\n{'size':>6} {'python ms':>11} {'numpy ms':>10}  winner")
for n in (4, 16, 64, 256, 1024):
    m = [[(i * n + j) % 7 / 7 for j in range(n)] for i in range(n)]
    v = [j % 5 / 5 for j in range(n)]
    M, V = np.array(m), np.array(v)
    assert np.allclose(matvec(m, v), M @ V)          # same answer first
    py = best_time(matvec, m, v) * 1000
    npt = best_time(lambda: np.array(m) @ np.array(v)) * 1000
    print(f"{n:>6} {py:>11.4f} {npt:>10.4f}  {'NumPy' if npt < py else 'Python'}")
