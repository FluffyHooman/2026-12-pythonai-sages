def dumps(obj, /, *, fieldseparator=',', recordseparator=';'):
    keys = sorted(set(key for row in obj for key in row.keys()))
    values = [[row.get(key,'') for key in keys] for row in obj]
    header = fieldseparator.join(str(x) for x in keys)
    rows = [fieldseparator.join(str(x) for x in row) for row in values]
    result = recordseparator.join([header] + rows)
    return result


result = dumps(DATA)