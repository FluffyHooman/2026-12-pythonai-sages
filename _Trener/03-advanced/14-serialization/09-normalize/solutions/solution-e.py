def normalize(types, data):
    schema = get_annotations(types)
    result = []
    for obj in data:
        origin = type(obj)
        args = {k: schema[k](v) for k,v in vars(obj).items()}
        result.append(origin(**args))
    return result


result = normalize(Types, DATA)