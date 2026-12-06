def dumps(obj, /, *, fieldseparator=',', recordseparator=';'):
    keys = list(obj.keys())
    values = list(obj.values())
    header = fieldseparator.join(str(x) for x in keys)
    row = fieldseparator.join(str(x) for x in values)
    result = recordseparator.join([header, row])
    return result


result = dumps(DATA)