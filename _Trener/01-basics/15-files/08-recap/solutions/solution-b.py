with open(FILE, mode='rt') as file:
    data = [line.strip().split() for line in file]

result = {}
for row in data:
    ip = row[0]
    hosts = row[1:]
    if ip not in result:
        result[ip] = []
    result[ip] += hosts