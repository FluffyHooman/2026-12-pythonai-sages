def myrange(start=0, stop=None, step=1):
    current = start
    while current < stop:
        yield current
        current += step

# %% Alternatively
def myrange(start=0, stop=None, step=1):
    current = start
    result = []
    while current < stop:
        result.append(current)
        current += step
    return result