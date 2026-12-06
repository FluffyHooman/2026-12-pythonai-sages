split = tuple(DATA.splitlines())
valid = filter(is_valid, split)
transformed = map(transform, valid)
result = list(transformed)