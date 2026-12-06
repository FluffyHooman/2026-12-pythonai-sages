def isnumeric(*args, **kwargs):
    args += tuple(kwargs.values())

    if not args:
        raise TypeError('At least one argument is required')

    for arg in args:
        if not isinstance(arg, int|float):
            return False
        if isinstance(arg, bool):
            return False
    return True


# %% Alternatively
def valid(arg):
    return type(arg) in (int, float)

def isnumeric(*args, **kwargs):
    if not (args or kwargs):
        raise TypeError('At least one argument is required')

    a = all(valid(x) for x in args)
    b = all(valid(x) for x in kwargs.values())
    return a and b


# %% Alternatively
def valid(arg):
    return type(arg) in (int, float)

def isnumeric(*args, **kwargs):
    if not (args or kwargs):
        raise TypeError('At least one argument is required')

    arguments = args + tuple(kwargs.values())
    return all(valid(arg) for arg in arguments)