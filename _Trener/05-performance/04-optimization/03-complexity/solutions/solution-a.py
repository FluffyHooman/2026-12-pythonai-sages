lines = [x.strip() for x in DATA.splitlines()]

result = []
for line in lines:
    if len(line) == 0:
        continue
    if line.startswith('#'):
        continue
    records = line.split()
    result.append({
        'ip': records[0],
        'hosts': records[1:],
    })