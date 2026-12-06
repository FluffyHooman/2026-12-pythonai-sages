---
url: https://python3.info/intermediate/csv/dump.html
---

# CSV Dump
* `csv.writer()`
* `csv.DictWriter()`

```pycon



```

## Sequence
* tuple -> string
* `open(file, mode='wt', encoding='utf-8')`
* `csv.writer(file)`
* `writer.writerow(row)`

```pycon



```

## List of Sequences
* list[tuple] -> string
* `open(file, mode='wt', encoding='utf-8')`
* `csv.writer(file)`
* `writer.writerows(rows)`

```pycon



```

## Mapping
* dict -> string
* `open(file, mode='wt', encoding='utf-8')`
* `csv.DictWriter(file, fieldnames)`
* `result.writeheader()`
* `result.writerow(DATA)`

```pycon



```

## List of Mappings
* list[dict] -> string
* `fieldnames = sorted(set(str(key) for row in DATA for key in row.keys()))`
* `csv.DictWriter(file, fieldnames)`
* `result.writeheader()`
* `result.writerows(DATA)`

```pycon



```

## List of Objects
* `vars(obj)` converts `obj` to `dict`

```pycon



```

