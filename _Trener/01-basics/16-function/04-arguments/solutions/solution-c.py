def translate(string):
    return ''.join(PL.get(x, x) for x in string)