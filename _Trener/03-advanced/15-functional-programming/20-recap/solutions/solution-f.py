def myreduce(function, iterable):
    if len(iterable) == 1:
        return iterable[0]
    *head, last = iterable
    earlier = myreduce(function, head)
    return function(earlier, last)