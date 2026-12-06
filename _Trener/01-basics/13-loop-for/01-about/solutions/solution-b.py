result = {}

for color in DATA:
    if color not in result:
        result[color] = 0
    result[color] += 1