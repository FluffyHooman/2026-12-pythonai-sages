def decoder(obj):
    for key, value in obj.items():
        if key == 'lastlogin' and value is not None:
            obj[key] = date.fromisoformat(value)
    return obj


result = json.loads(DATA, object_hook=decoder)