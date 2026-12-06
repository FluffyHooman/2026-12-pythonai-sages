def function(data):
    result = []
    for line in data.splitlines():
        if line.startswith('#'):
            continue
        username, _, uid, *_ = line.split(':')
        if int(uid) < 1000:
            result.append(username)
    return result


def generator(data):
    for line in data.splitlines():
        if line.startswith('#'):
            continue
        username, _, uid, *_ = line.split(':')
        if int(uid) < 1000:
            yield username