def dump(obj, filename, /, *, fieldseparator=',', recordseparator=';', lineterminator='\n', encoding='utf-8'):
    result = dumps(obj, fieldseparator=fieldseparator, recordseparator=recordseparator)
    with open(filename, mode='wt', encoding=encoding) as file:
        file.write(result + lineterminator)