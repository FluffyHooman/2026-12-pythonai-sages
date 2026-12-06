class Movie:
    def __init__(self, title, director):
        self.title = title
        self.director = director

    @classmethod
    def from_json(cls, string: str):
        data = json.loads(string)
        title = data.get('title')
        director = data.get('director')
        return cls(title=title, director=director)


class ScienceFiction(Movie):
    pass

class History(Movie):
    pass

class Adventure(Movie):
    pass