# Date: 2025-04-25
# Python: 3.13.3
# IPython: 9.1.0
# System: macOS 15.3.2
# Computer: MacBook M3 Max
# CPU: 16 cores (12 performance and 4 efficiency) / 3nm
# RAM: 128 GB RAM LPDDR5


# %%timeit -n 1000 -r 1000
result = []
for row in DATA:
    for key in row.keys():
        if key not in result:
            result.append(key)
# 633 ns ± 81 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 633 ns ± 80.6 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 640 ns ± 73.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = []
for row in DATA:
    for key in row.keys():
        result.append(key)
result = set(result)
# 631 ns ± 85 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 642 ns ± 118 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 630 ns ± 85.4 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = set()
for row in DATA:
    for key in row.keys():
        result.add(key)
# 523 ns ± 25.8 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 533 ns ± 60.7 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 531 ns ± 62.6 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -n 1000 -r 1000
result = set()
for row in DATA:
    result.update(row.keys())
# 480 ns ± 65.5 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 479 ns ± 59.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 474 ns ± 66.5 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = set()
for row in DATA:
    result.update(row)
# 293 ns ± 36.8 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 299 ns ± 48.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 301 ns ± 50.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = set(key for row in DATA for key in row.keys())
# 714 ns ± 94.5 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 709 ns ± 96.4 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 714 ns ± 116 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -n 1000 -r 1000
result = set(key for row in DATA for key in row)
# 600 ns ± 66.7 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 610 ns ± 76.5 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 601 ns ± 71.4 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -n 1000 -r 1000
result = {*row for row in DATA}
# 193 ns ± 35.6 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 197 ns ± 43.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 202 ns ± 47 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)