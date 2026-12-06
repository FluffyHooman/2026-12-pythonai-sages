def myzip(a, b, strict=False):
    if strict:
        if len(b) < len(a):
            raise ValueError('myzip() argument 2 is shorter than argument 1')
        if len(b) > len(a):
            raise ValueError('myzip() argument 2 is longer than argument 1')

    length = min(len(a), len(b))
    for i in range(length):
        yield a[i], b[i]