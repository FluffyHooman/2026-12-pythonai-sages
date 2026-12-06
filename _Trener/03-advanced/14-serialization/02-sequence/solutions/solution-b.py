def loads(string, /, *, fieldseparator=','):
    result = string.split(fieldseparator)
    return result


result = loads(DATA)