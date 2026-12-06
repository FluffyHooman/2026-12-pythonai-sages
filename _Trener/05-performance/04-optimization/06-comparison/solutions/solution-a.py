# Date: 2025-04-25
# Python: 3.13.3
# IPython: 9.1.0
# System: macOS 15.3.2
# Computer: MacBook M3 Max
# CPU: 16 cores (12 performance and 4 efficiency) / 3nm
# RAM: 128 GB RAM LPDDR5

# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
for number in DATA:
    if 0 <= number <= 3:
        result['small'] += 1
    elif 3 <= number <= 7:
        result['medium'] += 1
    elif 7 <= number <= 10:
        result['large'] += 1
# 3.84 μs ± 170 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.87 μs ± 212 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.88 μs ± 229 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = 0 <= number <= 3
MEDIUM = 3 <= number <= 7
LARGE = 7 <= number <= 10

for number in DATA:
    if SMALL:
        result['small'] += 1
    elif MEDIUM:
        result['medium'] += 1
    elif LARGE:
        result['large'] += 1




# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
for number in DATA:
    if number < 0:
        raise ValueError
    elif number < 3:
        result['small'] += 1
    elif number < 7:
        result['medium'] += 1
    elif number < 10:
        result['large'] += 1
# 2.7 μs ± 208 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 2.65 μs ± 136 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 2.67 μs ± 154 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
for number in DATA:
    if number in range(0, 3):
        result['small'] += 1
    elif number in range(3, 7):
        result['medium'] += 1
    elif number in range(7, 10):
        result['large'] += 1
# 6.07 μs ± 310 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 6.02 μs ± 146 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 6.03 μs ± 204 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = range(0, 3)
MEDIUM = range(3, 7)
LARGE = range(7, 10)
for number in DATA:
    if number in SMALL:
        result['small'] += 1
    elif number in MEDIUM:
        result['medium'] += 1
    elif number in LARGE:
        result['large'] += 1
# 4.24 μs ± 163 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 4.23 μs ± 174 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 4.26 μs ± 209 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)

# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = set(range(0, 3))
MEDIUM = set(range(3, 7))
LARGE = set(range(7, 10))
for number in DATA:
    if number in SMALL:
        result['small'] += 1
    elif number in MEDIUM:
        result['medium'] += 1
    elif number in LARGE:
        result['large'] += 1



# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = [x for x in range(0, 3)]
MEDIUM = [x for x in range(3, 7)]
LARGE = [x for x in range(7, 10)]
for number in DATA:
    if number in SMALL:
        result['small'] += 1
    elif number in MEDIUM:
        result['medium'] += 1
    elif number in LARGE:
        result['large'] += 1
# 3.28 μs ± 233 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.28 μs ± 164 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.25 μs ± 174 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = {x for x in range(0, 3)}
MEDIUM = {x for x in range(3, 7)}
LARGE = {x for x in range(7, 10)}
for number in DATA:
    if number in SMALL:
        result['small'] += 1
    elif number in MEDIUM:
        result['medium'] += 1
    elif number in LARGE:
        result['large'] += 1
# 3.2 μs ± 164 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.19 μs ± 155 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3.19 μs ± 163 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
for number in DATA:
    if number in {x for x in range(0, 3)}:
        result['small'] += 1
    elif number in {x for x in range(3, 7)}:
        result['medium'] += 1
    elif number in {x for x in range(7, 10)}:
        result['large'] += 1
# 11.2 μs ± 505 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 11.4 μs ± 288 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 11.3 μs ± 247 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
SMALL = {0,1,2}
MEDIUM = {3,4,5,6}
LARGE = {7,8,9}
for number in DATA:
    if number in SMALL:
        result['small'] += 1
    elif number in MEDIUM:
        result['medium'] += 1
    elif number in LARGE:
        result['large'] += 1
# 2.99 μs ± 210 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 3 μs ± 210 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 2.95 μs ± 185 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
result = {'small': 0, 'medium': 0, 'large': 0}
for number in DATA:
    if number in {0,1,2}:
        result['small'] += 1
    elif number in {3,4,5,6}:
        result['medium'] += 1
    elif number in {7,8,9}:
        result['large'] += 1
# 2.74 μs ± 156 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 2.73 μs ± 187 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 2.73 μs ± 157 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)