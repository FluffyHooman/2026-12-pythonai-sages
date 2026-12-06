def encoder(obj):
    return vars(obj)


result = json.dumps(DATA, default=encoder)