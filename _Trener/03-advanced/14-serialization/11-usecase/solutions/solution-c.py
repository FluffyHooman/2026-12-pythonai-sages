def convert(element):
    for type in [int, float, str]:
        try:
            return type(element)
        except ValueError:
            pass


def loads(data):
    lines = [tuple(x.split(',')) for x in DATA.splitlines()]
    header, *rows = [tuple(convert(x) for x in line) for line in lines]
    rows = [tuple(values)+(ENCODER[species],) for *values,species in rows]
    result = []
    result.append(header)
    result.extend(rows)
    return result

result = loads(DATA)