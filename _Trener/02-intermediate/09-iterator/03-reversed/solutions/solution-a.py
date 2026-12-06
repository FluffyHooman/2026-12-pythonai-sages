def myreversed(iterable):
    for item in iterable[::-1]:
        yield item

# %% Alternatively
def myreversed(iterable):
    start = len(iterable) - 1
    stop = -1
    step = -1
    for index in range(start, stop, step):
        yield iterable[index]

# %% Alternatively
def myreversed(iterable):
    i = len(iterable) - 1
    while i >= 0:
        item = iterable[i]
        yield item
        i -= 1