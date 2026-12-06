def normalize(types, data):
    origin = type(types)
    args = zip(types, data, strict=True)
    return origin(t(d) for t,d in args)


result = normalize(TYPES, DATA)