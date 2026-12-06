---
url: https://python3.info/advanced/serialization/about.html
---

# Serialization About
* What is serialization?
* Serialization - convert object to string for save to file or send over network
* Deserialization - recreating object from string with serialized data
* Dumps = object -> str (convert object to string)
* Loads = str -> object (reconstruct object from string)
* Dump = object -> file (convert object and write result to file)
* Load = file -> object (reconstruct object from data in file)

```pycon



```

## Formats
* CSV
* JSON
* XML
* YAML
* Pickle
* TOML

```pycon



```

## Naive Example
* object -> string
* `data = ['Alice', 'Bob', 'Carol']`
* `str(object)` -> will convert the object to a string representation
* `eval(str)` -> will evaluate the string representation and reconstruct the original object
* Mind, that eval is dangerous and should be avoided in production code, as it can execute arbitrary code.
* Do not use eval on untrusted input, as it can lead to very serious security vulnerabilities.

```pycon



```

## Dumps
* object -> string
* `def dumps(obj, /, *, fieldseparator=',')`
* `data = ['Alice', 'Bob', 'Carol']`

```pycon



```

## Loads
* string -> object
* `def loads(string, /, *, fieldseparator=',')`
* `data = 'Alice,Bob,Carol'`

```pycon



```

## Dump
* object -> file
* object -> string -> file
* `def dump(obj, filename, /, *, fieldseparator=',', lineterminator='\n', encoding='utf-8')`
* `data = ['Alice', 'Bob', 'Carol']`
* `dump(data, '/tmp/myfile.dat')`

```pycon



```

## Load
* file -> object
* file -> string -> object
* `def load(filename, /, *, fieldseparator=',', lineterminator='\n', encoding='utf-8')`
* `load('/tmp/myfile.dat')`

```pycon



```

