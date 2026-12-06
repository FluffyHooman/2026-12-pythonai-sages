def ascsv(sequence):
    return ','.join(f'"{x}"' for x in sequence)

def dump(data, file):
    header = sorted(set(key for row in data for key in row.keys()))
    rows = [tuple(row.get(x,'') for x in header) for row in data]

    result = []
    result.append(ascsv(header))
    result.extend(ascsv(row) for row in rows)

    to_write = '\n'.join(result) + '\n'
    with open(file, mode='wt', encoding='utf-8') as f:
        f.write(to_write)

result = dump(DATA, FILE)