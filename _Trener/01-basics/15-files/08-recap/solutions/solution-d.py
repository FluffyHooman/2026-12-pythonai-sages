with open(FILE, mode='rt') as file:
    lines = file.readlines()

result = []
for line in lines:
    line = line.strip()

    if len(line) == 0:
        continue
    if line.startswith('#'):
        continue

    row = line.split()
    ip = row[0]
    hosts = row[1:]

    found = False
    for record in result:
        if record['ip'] == ip:
            record['hosts'] += hosts
            found = True
            break

    if not found:
        row = {'ip': ip, 'hosts': hosts}
        result.append(row)