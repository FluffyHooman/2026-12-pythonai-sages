def myzip(a, b):
    result = []
    times = min(len(a), len(b))
    for i in range(times):
        row = (a[i], b[i])
        result.append(row)
        i += 1
    return result