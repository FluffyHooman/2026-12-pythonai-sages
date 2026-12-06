def a(data):
    result = []
    for x in data:
        result.append(x**2)
    return result

def b(data):
    for x in data:
        yield x**2