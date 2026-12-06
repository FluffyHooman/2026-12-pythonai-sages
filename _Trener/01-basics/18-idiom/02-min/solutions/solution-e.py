def mymin(iterable):
    result = iterable[0]
    for item in iterable[1:]:
        if item < result:
            result = item
    return result