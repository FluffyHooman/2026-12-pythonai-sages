def myenumerate(iterable, start=0):
    i = start
    for item in iterable:
        yield (i, item)
        i += 1


# %% Alternative
def myenumerate(iterable, start=0):
    result = []
    i = start
    for item in iterable:
        result.append((i, item))
        i += 1
    return result