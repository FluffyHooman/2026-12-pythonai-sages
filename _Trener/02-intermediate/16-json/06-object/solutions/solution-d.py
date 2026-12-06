def decoder(data):
    clsname = data.pop('_clsname')
    cls = globals()[clsname]
    instance = cls(**data)
    return instance


result = json.loads(DATA, object_hook=decoder)