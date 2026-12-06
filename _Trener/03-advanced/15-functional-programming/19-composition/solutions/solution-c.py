split = tuple(DATA.splitlines())
stripped = map(str.strip, split)
valid = filter(is_valid, stripped)
result = map(transform, valid)