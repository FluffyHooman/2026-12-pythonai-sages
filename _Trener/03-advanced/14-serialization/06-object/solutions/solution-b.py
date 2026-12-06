def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    records = string.split(recordseparator)
    keys, values = [record.split(fieldseparator) for record in records]
    data = dict(zip(keys,values))
    result = User(**data)
    return result

result = loads(DATA)