result = []
until = len(DATA)
i = 0

while i < until:
    line = DATA[i]
    i += 1
    if len(line) == 0:
        continue
    if line.isspace():
        continue
    if line.startswith('#'):
        continue
    result.append(line)