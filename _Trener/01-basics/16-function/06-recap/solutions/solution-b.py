def mymax(data):
    max = data[0]

    for value in data:
        if value > max:
            max = value

    return max