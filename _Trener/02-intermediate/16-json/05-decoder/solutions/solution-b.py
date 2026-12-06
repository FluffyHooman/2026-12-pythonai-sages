class Decoder(json.JSONDecoder):
    def default(self, obj):
        for key, value in obj.items():
            if key == 'lastlogin' and value is not None:
                obj[key] = date.fromisoformat(value)
        return obj

    def __init__(self):
        super().__init__(object_hook=self.default)


result = json.loads(DATA, cls=Decoder)