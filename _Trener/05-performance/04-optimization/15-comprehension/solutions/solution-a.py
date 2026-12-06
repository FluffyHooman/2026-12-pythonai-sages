result = all(value >= 1.0
             for row in rows
             for value in row
             if isinstance(value, int|float))

# %% Alternatively

# %%timeit -r1000 -n1000
checks = []
for row in rows:
    for value in row:
        if isinstance(value, int|float):
            checks.append(value >= 1.0)
result = all(checks)
# 8.2 μs ± 410 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = True
for row in rows:
    for value in row:
        if isinstance(value, int|float):
            if value < 1.0:
                result = False
# 7.82 μs ± 341 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = True
for row in rows:
    for value in row:
        if isinstance(value, int|float):
            if value < 1.0:
                result = False
                break
# 7.17 μs ± 353 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = True
for row in rows:
    for value in row:
        if isinstance(value, int|float):
            if value < 1.0:
                result = False
                break
    if not result:
        break
# 1.4 μs ± 126 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = all(value >= 1.0
             for row in rows
             for value in row
             if isinstance(value, int|float))
# 1.52 μs ± 119 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = all(value >= 1.0 for row in rows for value in row if isinstance(value, int|float))
# 1.55 μs ± 128 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -r1000 -n1000
result = all(v>=1.0 for x in rows for v in x if isinstance(v,int|float))
# 1.53 μs ± 136 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -r1000 -n1000
result = all(x>=1.0 for *X,y in rows for x in X if isinstance(x, int|float))
# 1.5 μs ± 157 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -r1000 -n1000
result = not any(value<1.0 for row in rows for value in row[:-1])
# 243 ns ± 28.2 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -r1000 -n1000
result = all(min(values) >= 1.0 for *values,species in rows)
# 294 ns ± 27.8 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -r1000 -n1000
result = all(min(X)>=1.0 for *X,y in rows)
# 298 ns ± 43.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)