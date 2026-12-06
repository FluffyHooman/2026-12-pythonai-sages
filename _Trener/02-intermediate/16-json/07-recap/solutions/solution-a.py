data = [dict(zip(header,row)) for row in rows]

with open(FILE, mode='wt') as file:
    json.dump(data, file)