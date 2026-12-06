def asuser(record):
    firstname = record.get('firstname')
    lastname = record.get('lastname')
    addresses = record.get('addresses')
    avals = map(dict.values, addresses)
    aobjs = starmap(Address, avals)
    return User(firstname, lastname, addresses=tuple(aobjs))


result = map(asuser, DATA)