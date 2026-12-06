with open(FILE, mode='rt') as file:
    data = json.load(file)

header = tuple(sorted(set(key for row in data for key in row.keys())))
rows = [tuple(row.get(key) for key in header) for row in data]

result = []
result.append(header)
result.extend(rows)