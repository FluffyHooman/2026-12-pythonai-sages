# Date: 2025-04-25
# Python: 3.13.3
# IPython: 9.1.0
# System: macOS 15.3.2
# Computer: MacBook M3 Max
# CPU: 16 cores (12 performance and 4 efficiency) / 3nm
# RAM: 128 GB RAM LPDDR5



def mean(*args):
    return sum(args) / len(args)

# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 86.5 ns ± 19 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 91.7 ns ± 23.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 85.1 ns ± 17.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


def mean(*args):
    if not args:
        raise ValueError('Invalid argument')
    return sum(args) / len(args)


# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 89.7 ns ± 19.6 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 90.1 ns ± 19.7 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 91 ns ± 19.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


def mean(*args):
    if len(args) == 0:
        raise ValueError('Invalid argument')
    return sum(args) / len(args)

# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 97.8 ns ± 21.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 99 ns ± 22.7 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 96.6 ns ± 20.2 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


def mean(*args):
    assert args, 'Invalid argument'
    return sum(args) / len(args)

# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 92.2 ns ± 22.2 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 92 ns ± 23 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 92.8 ns ± 23.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


def mean(*args):
    assert len(args) > 0, 'Invalid argument'
    return sum(args) / len(args)
# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 93 ns ± 16.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 98.6 ns ± 25.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 98.2 ns ± 21.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)



def mean(*args):
    try:
        return sum(args) / len(args)
    except ZeroDivisionError:
        raise ValueError('Invalid argument')

# %%timeit -n 1000 -r 1000
mean(1,2,3,4)
# 87.4 ns ± 20.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 91.9 ns ± 22.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 87.7 ns ± 19.9 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# https://docs.python.org/dev/whatsnew/3.11.html#optimizations
# "Zero-cost" exceptions are implemented.
# The cost of try statements is almost eliminated when no exception is raised.