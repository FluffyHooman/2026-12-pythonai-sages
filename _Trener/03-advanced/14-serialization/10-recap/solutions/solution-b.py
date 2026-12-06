def convert(element):
    for type in [int, float, str]:
        try:
            return type(element)
        except ValueError:
            pass


def loads(data):
    lines = [tuple(x.split(',')) for x in DATA.splitlines()]
    return [tuple(convert(x) for x in line) for line in lines]


result = loads(DATA)