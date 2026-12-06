def normalize(types, data):
    origin = type(types)
    args = []
    for rowtypes, rowdata in zip(types, data, strict=True):
        row = {k: t(rowdata[k]) for k,t in rowtypes.items()}
        args.append(row)
    return origin(args)


result = normalize(TYPES, DATA)