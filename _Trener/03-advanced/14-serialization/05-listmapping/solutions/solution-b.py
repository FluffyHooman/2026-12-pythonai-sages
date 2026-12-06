def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    records = string.split(recordseparator)
    keys, *values = [record.split(fieldseparator) for record in records]
    result = [dict(zip(keys, row)) for row in values]
    return result


result = loads(DATA)