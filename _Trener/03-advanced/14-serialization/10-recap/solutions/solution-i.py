def ascsv(sequence):
    return ','.join(f'"{x}"' for x in sequence)

def dump(data):
    header = sorted(set(key for row in data for key in vars(row).keys()))
    rows = [tuple(vars(row).get(x,'') for x in header) for row in data]

    result = []
    result.append(ascsv(header))
    result.extend(ascsv(row) for row in rows)
    return '\n'.join(result) + '\n'


result = dump(DATA)