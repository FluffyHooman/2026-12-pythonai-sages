def load(filename, fieldseparator=','):
    with open(filename, mode='rt', encoding='utf-8') as file:
        data = file.read()
    return data.split(fieldseparator)