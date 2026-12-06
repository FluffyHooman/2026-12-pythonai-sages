---
url: https://python3.info/intermediate/star/arguments.html
---

# Star Arguments
* Unpack and Arbitrary Number of Parameters and Arguments
* `*` is used for positional arguments
* `**` is used for keyword arguments
* `function(*args)` - unpacks from sequence (`tuple`, `list`, `set`, etc)
* `function(**kwargs)` - unpacks from mapping (`dict`, etc)
* `function(*args, **kwargs)` - unpacks from sequence and mappings

```pycon



```

## Recap
* `*` is used for positional arguments
* `**` is used for keyword arguments
* `myfunc(*data)` - unpacks from sequence (`tuple`, `list`, `set`, etc)
* `myfunc(**data)` - unpacks from mapping (`dict`, etc)
* `myfunc(*data1, **data2)` - unpacks from sequence and mappings
* Create one object from sequence
* Create one object from mapping
* Create many objects from sequence of sequences
* Create many objects from sequence of mappings
* Old way to merge dicts `dict(**data1, **data2)` or `{**data1, **data2}`
* Since Python 3.9 merge dicts with: `data1 | data2`

```pycon



```

## Positional Arguments
* `function(*args)` - unpacks from sequence (`tuple`, `list`, `set`, etc)
* `*` is used for positional arguments
* There is no convention, so you can use any name, for example `*args`

```pycon



```

## Keyword Arguments
* `function(**kwargs)` - unpacks from mapping (`dict`, etc)
* `**` is used for keyword arguments
* There is no convention, so you can use any name, for example `**kwargs`

```pycon



```

## Positional and Keyword Arguments
* `function(*args, **kwargs)` - unpacks from sequence and mappings
* `*` is used for positional arguments
* `**` is used for keyword arguments
* There is no convention, so you can use any name, for example `*args`
* There is no convention, so you can use any name, for example `**kwargs`

```pycon



```

## Merge Kwargs
* `function(**kwargs1, **kwargs2)`

```pycon



```

## Merge Dicts
* `dict(**data1, **data2)` - old way
* `{**data1, **data2}` - old way
* `data1 | data2` - since Python 3.9 preferred way

```pycon



```

## Create Objects
* One object from sequence
* One object from mapping
* Many objects from sequence of sequences
* Many objects from sequence of mappings

```pycon



```

