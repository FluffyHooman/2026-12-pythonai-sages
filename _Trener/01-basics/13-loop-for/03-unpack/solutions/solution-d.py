result = set()

for firstname, lastname, group in DATA[1:]:
    if group is not None:
        result.add(group)