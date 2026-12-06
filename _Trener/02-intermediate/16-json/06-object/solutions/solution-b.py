def encoder(obj):
    clsname = type(obj).__name__
    data = vars(obj)
    result = {'_clsname': clsname, **data}
    return result


result = json.dumps(DATA, default=encoder)