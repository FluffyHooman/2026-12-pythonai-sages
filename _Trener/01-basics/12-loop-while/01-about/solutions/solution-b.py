i = 0
until = len(DATA)

while i < until:
    color = DATA[i]
    i += 1

    if color == 'red':
        red += 1
    elif color == 'green':
        green += 1
    elif color == 'blue':
        blue += 1