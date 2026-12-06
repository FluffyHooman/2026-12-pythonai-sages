def upper(data):
    if not data:
        return ()
    head, *tail = data
    current = head.upper()
    remainder = upper(tail)
    return (current,) + remainder