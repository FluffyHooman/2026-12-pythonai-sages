---
url: https://python3.info/pandas/read/json.html
---

# Read JSON
* File paths works also with URLs
* File can be compressed with `.gz`, `.bz2`, `.zip`, `.xz`

```pycon



```

## Parameters
* `path_or_buf` - str, path object or file-like object
* `encoding` - str, default None. If None, defaults to 'utf-8'.
* `compression` - str or dict, default 'infer'. If 'infer' and path_or_buf is path-like, then detect compression from the following extensions: '.gz', '.bz2', '.zip', or '.xz' (otherwise no compression).

```pycon



```

## Compressed
* `pd.read_json('myfile.zip', compression='zip')`
* If the extension is `.gz`, `.bz2`, `.zip`, and `.xz`, the corresponding compression method is automatically selected

```pycon



```

## JSON Pretty-Printing
* `python -m json`

```pycon



```

