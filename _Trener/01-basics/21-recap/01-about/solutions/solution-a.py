def read(filepath, encoding='utf-8'):
    with open(filepath, mode='rt', encoding=encoding) as file:
        return file.read()