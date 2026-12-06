def mymin(data):
    min = data[0]

    for value in data:
        if value < min:
            min = value

    return min