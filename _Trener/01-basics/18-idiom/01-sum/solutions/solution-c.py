result = sum(sum(x for x in row if isinstance(x, int|float)) for row in DATA)

# %% Alternatively
result = result = sum(sum(row[:-1]) for row in DATA[1:])