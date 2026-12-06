def loads(data):
    rows = [x.split(',') for x in data.splitlines()]
    return [dict(zip(HEADER,row)) for row in rows]


result = loads(DATA)