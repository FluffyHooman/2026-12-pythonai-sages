def encoder(obj):
    if isinstance(obj, datetime|date):
        return obj.isoformat()
    raise NotImplementedError(f'Unsupported type: {type(obj)}')


result = json.dumps(DATA, default=encoder)