result = {'small': 0,'medium': 0,'large': 0}

for digit in DATA:
    if 0 <= digit < 3:
        result['small'] += 1
    elif 3 <= digit < 7:
        result['medium'] += 1
    elif 7 <= digit < 10:
        result['large'] += 1