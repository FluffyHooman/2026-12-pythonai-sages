def dumps(obj, /, *, fieldseparator=',', recordseparator=';'):
    data = vars(obj)
    keys = sorted(data.keys())
    values = [data.get(key,'') for key in keys]
    header = fieldseparator.join(str(x) for x in keys)
    row = fieldseparator.join(str(x) for x in values)
    result = recordseparator.join([header, row])
    return result


result = dumps(DATA)