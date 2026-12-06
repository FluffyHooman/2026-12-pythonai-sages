def normalize(types, data):
    origin = type(types)
    args = {k: t(data[k]) for k,t in types.items()}
    return origin(args)


result = normalize(TYPES, DATA)