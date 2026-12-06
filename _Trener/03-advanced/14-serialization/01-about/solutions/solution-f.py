def load(filename, /, *, fieldseparator=',', recordseparator=';'):
    with open(filename, mode='rt', encoding='utf-8') as file:
        data = file.read().strip()
    return loads(data)


result = load(FILE)