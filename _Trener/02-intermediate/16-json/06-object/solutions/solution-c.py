def decoder(obj):
    return User(**obj)


result = json.loads(DATA, object_hook=decoder)