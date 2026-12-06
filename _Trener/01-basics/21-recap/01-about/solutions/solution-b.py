def asrecords(string, separator=':', comment='#'):
    result = []
    for line in string.splitlines():
        if len(line) == 0:
            continue
        if line.startswith(comment):
            continue
        record = tuple(line.split(separator))
        result.append(record)
    return result