def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    records = string.split(recordseparator)
    keys, *values = [record.split(fieldseparator) for record in records]
    result = [dict(zip(keys, row)) for row in values]
    return [User(**row) for row in result]


result = loads(DATA)