def convert(element):
    for type in [int, float, str]:
        try:
            return type(element)
        except ValueError:
            pass


def loads(data):
    lines = [tuple(x.split(',')) for x in DATA.splitlines()]
    header, *rows = [tuple(convert(x) for x in line) for line in lines]
    nrows,nvalues,*labels = header
    encoder = dict(enumerate(labels))
    return [tuple(values)+(encoder[species],) for *values,species in rows]


result = loads(DATA)