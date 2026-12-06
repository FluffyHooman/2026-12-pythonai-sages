result = {}
times = min(len(HEADER), len(ROW))

for i in range(times):
    key = HEADER[i]
    value = ROW[i]
    result[key] = value