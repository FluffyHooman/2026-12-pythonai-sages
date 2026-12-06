class Encoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime|date):
            return obj.isoformat()
        return super().default(obj)


result = json.dumps(DATA, cls=Encoder)