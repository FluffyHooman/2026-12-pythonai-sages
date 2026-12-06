header = DATA[0]
rows = DATA[1:]

result = []
for row in rows:
    data = {}
    times = min(len(header), len(row))
    for i in range(times):
        key = header[i]
        value = row[i]
        data[key] = value
    result.append(data)