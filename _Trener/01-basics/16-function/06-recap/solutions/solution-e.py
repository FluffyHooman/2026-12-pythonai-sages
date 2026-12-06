def myenumerate(data):
    result = []
    i = 0
    for element in data:
        result.append((i, element))
        i += 1
    return result