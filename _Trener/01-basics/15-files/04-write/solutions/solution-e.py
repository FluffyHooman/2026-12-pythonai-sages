data = []
for row in DATA:
    values = [str(x) for x in row]
    line = ','.join(values) + '\n'
    data.append(line)

with open(FILE, mode='wt', encoding='utf-8') as file:
    file.writelines(data)