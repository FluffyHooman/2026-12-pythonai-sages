def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    records = string.split(recordseparator)
    result = [record.split(fieldseparator) for record in records]
    return result


result = loads(DATA)