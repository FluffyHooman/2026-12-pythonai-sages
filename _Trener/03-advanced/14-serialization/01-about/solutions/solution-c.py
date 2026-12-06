def dump(data, filename, fieldseparator=','):
    to_write = fieldseparator.join(data)
    with open(filename, mode='wt', encoding='utf-8') as file:
        file.write(to_write)