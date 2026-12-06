result = set()
result.update(a[::2])
result.update(b[::2])

# %% Alternatively
result = set(a[::2]) | set(b[::2])