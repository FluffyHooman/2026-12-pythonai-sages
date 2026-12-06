result = []

for row in DATA:
    for key in row.keys():
        if key not in result:
            result.append(key)