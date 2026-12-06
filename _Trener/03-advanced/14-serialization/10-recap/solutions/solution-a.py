def loads(data):
    return [tuple(x.split(',')) for x in DATA.splitlines()]

result = loads(DATA)