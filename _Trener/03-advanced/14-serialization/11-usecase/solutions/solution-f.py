def convert(sequence):
    for item in sequence:
        try:
            yield float(item)
        except ValueError:
            yield item


def loads(data):
    header, *lines = [tuple(x.split(',')) for x in data.splitlines()]
    return [dict(zip(header,convert(line))) for line in lines]

result = loads(DATA)