def higher(func):
    def lower(*args, **kwargs):
        return func(*args, **kwargs)
    return lower


def say_hello():
    return 'hello'


result = higher(say_hello)

del higher

result()