def asgroups(records, delimiter=','):
    result = {}
    for record in records:
        name = record[0]
        members = record[3].split(delimiter)
        for member in members:
            if members == ['']:
                continue
            if member not in result:
                result[member] = []
            result[member].append(name)
    return result