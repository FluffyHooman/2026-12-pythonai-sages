def isnumeric(*args):
    if not args:
        raise TypeError('At least one argument is required')

    for arg in args:
        if not isinstance(arg, int|float):
            return False
        if isinstance(arg, bool):
            return False
    return True