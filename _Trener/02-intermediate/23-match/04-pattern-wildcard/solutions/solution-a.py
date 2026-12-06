def myrange(*args, **kwargs):
    if kwargs:
        raise TypeError('myrange() takes no keyword arguments')

    match len(args):
        case 3: start, stop, step = args
        case 2: start, stop, step = args[0], args[1], 1
        case 1: start, stop, step = 0, args[0], 1
        case 0: raise TypeError('myrange expected at least 1 argument, got 0')
        case _: raise TypeError(f'myrange expected at most 3 arguments, got {len(args)}')

    current = start
    result = []
    while current < stop:
        result.append(current)
        current += step
    return result