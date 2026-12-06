---
url: https://python3.info/basics/files/binary.html
---

# Files Binary
* Text I/O over a binary storage (such as a file) is significantly slower than binary I/O over the same storage
* It requires conversions between unicode and binary data using a character codec
* This can become noticeable handling huge amounts of text data like large log files
* Source: https://docs.python.org/3/library/io.html#id3

```pycon



```

## Append Binary
* `mode='ab'` - append in binary mode

```pycon



```

## Write Binary
* `mode='wb'` - write in binary mode

```pycon



```

## Read Binary
* `mode='rb'` - read in binary mode

```pycon



```

## Seek
* Go to the n-th byte in the file
* Supports negative index (from end of file)

```pycon



```

