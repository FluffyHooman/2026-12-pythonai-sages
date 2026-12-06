def result(x):
    if not isinstance(x, Template):
        raise TypeError('Expected a Template instance')
    return True