def dumps(obj, /, *, fieldseparator=','):
    fields = [str(field) for field in obj]
    result = fieldseparator.join(fields)
    return result


result = dumps(DATA)