a: frozendict = frozendict({})
b: frozendict[str,str] = frozendict({'firstname': 'Alice', 'lastname': 'Apricot'})
c: frozendict[str,str | int] = frozendict({'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30})