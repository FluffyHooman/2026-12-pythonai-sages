---
url: https://python3.info/advanced/serialization/file.html
---

# Serialization Dump
* `dumps(object) -> str`
* `dump(object) -> file`

```pycon



```

## From File
* file -> list[dict]
* `def load(filename, /, *, fieldseparator=',', recordseparator=';', lineterminator='\n', encoding='utf-8')`
* `load('/tmp/myfile.dat')`

```pycon



```

## To File
* object -> file
* `def dump(obj, filename, /, *, fieldseparator=',', recordseparator=';', lineterminator='\n', encoding='utf-8')`
* `dump(DATA, '/tmp/myfile.dat')`

```pycon



```

## Recap
* `dumps(object) -> str`
* `dump(object) -> file`

```pycon



```

