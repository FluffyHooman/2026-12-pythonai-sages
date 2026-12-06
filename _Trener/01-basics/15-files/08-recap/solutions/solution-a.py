data = []
for ip, hosts in DATA.items():
    hosts = ' '.join(hosts)
    line = f'{ip} {hosts}\n'
    data.append(line)

with open(FILE, mode='w') as file:
    file.writelines(data)