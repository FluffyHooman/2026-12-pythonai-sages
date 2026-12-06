def normalize(types, data):
    origin = type(types)
    args = []
    for rowtypes, rowdata in zip(types, data, strict=True):
        roworigin = type(rowtypes)
        rowargs = zip(rowtypes, rowdata, strict=True)
        result = roworigin(t(d) for t,d in rowargs)
        args.append(result)
    return origin(args)


result = normalize(TYPES, DATA)