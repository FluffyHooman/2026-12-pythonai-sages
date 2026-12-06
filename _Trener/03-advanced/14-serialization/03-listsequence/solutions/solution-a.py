def dumps(obj, /, *, fieldseparator=',', recordseparator=';'):
    keys = list(obj[0])
    values = list(obj[1:])
    header = fieldseparator.join(str(x) for x in keys)
    rows = [fieldseparator.join(str(x) for x in row) for row in values]
    result = recordseparator.join([header] + rows)
    return result


result = dumps(DATA)