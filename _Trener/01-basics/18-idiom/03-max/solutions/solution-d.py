result = max(max(row[:-1]) for row in DATA[1:])

# %% Alternatively
result = max(value
             for row in DATA[1:]
             for value in row
             if isinstance(value, int|float))