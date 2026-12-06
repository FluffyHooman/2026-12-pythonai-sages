result = []
times = min(len(FIRSTNAMES), len(LASTNAMES))

for i in range(times):
    row = (FIRSTNAMES[i], LASTNAMES[i])
    result.append(row)