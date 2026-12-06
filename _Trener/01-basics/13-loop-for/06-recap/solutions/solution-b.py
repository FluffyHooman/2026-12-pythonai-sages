header = tuple(DATA[0].keys())

rows = []
for row in DATA:
    values = tuple(row.values())
    rows.append(values)


result = []
result.append(header)
result.extend(rows)