# Date: 2025-04-25
# Python: 3.13.3
# IPython: 9.1.0
# System: macOS 15.3.2
# Computer: MacBook M3 Max
# CPU: 16 cores (12 performance and 4 efficiency) / 3nm
# RAM: 128 GB RAM LPDDR5


# %%timeit -n 1000 -r 1000
features_train = [row[:-1] for row in rows[:split]]
features_test = [row[:-1] for row in rows[split:]]
labels_train = [row[-1] for row in rows[:split]]
labels_test = [row[-1] for row in rows[split:]]
# 717 ns ± 77.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 711 ns ± 75.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 713 ns ± 76.6 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
features = [row[:-1] for row in rows]
labels = [row[-1] for row in rows]
features_train = features[:split]
features_test = features[split:]
labels_train = labels[:split]
labels_test = labels[split:]
# 666 ns ± 67.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 662 ns ± 63.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 661 ns ± 72.1 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
train = [row for row in rows[:split]]
test = [row for row in rows[split:]]
features_train = [row[:-1] for row in train]
features_test = [row[:-1] for row in test]
labels_train = [row[-1] for row in train]
labels_test = [row[-1] for row in test]
# 776 ns ± 78 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 808 ns ± 74.3 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 778 ns ± 72 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)


# %%timeit -n 1000 -r 1000
features_train = [X for *X,y in rows[:split]]
features_test = [X for *X,y in rows[split:]]
labels_train = [y for *X,y in rows[:split]]
labels_test = [y for *X,y in rows[split:]]
# 1.74 μs ± 162 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 1.71 μs ± 140 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)
# 1.72 μs ± 115 ns per loop (mean ± std. dev. of 1000 runs, 1,000 loops each)