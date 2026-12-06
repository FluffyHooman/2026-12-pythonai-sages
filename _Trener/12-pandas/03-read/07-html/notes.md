---
url: https://python3.info/pandas/read/html.html
---

# Read HTML
* File paths works also with URLs

```pycon



```

## Storage Options
* `DATA = 'https://httpbin.io/headers'`
* `pd.read_json(DATA, storage_options={'User-Agent': 'myapp'})`
* `pd.read_json(DATA, storage_options={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15'})`
* Some websites require a specific User-Agent to be set in the request headers

```pycon



```

