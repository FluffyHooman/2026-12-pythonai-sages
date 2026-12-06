---
url: https://python3.info/basics/files/open.html
---

# Files Open
* `open()` - Opens file for reading or writing
* By default opens file in read text mode
* By default, text files are opened using `UTF-8` encoding
* You can specify different encoding using `encoding` parameter
* `FileNotFoundError` - When file does not exist
* `IsADirectoryError` - When trying to open a directory instead of a file
* `PermissionError` - When trying to open a file without required permissions

```pycon



```

## Open
* `open()` - Opens file for reading or writing
* By default opens file in read text mode

```pycon



```

## FileNotFoundError
* When file does not exist
* When directory in which file should be created does not exist

```pycon



```

## IsADirectoryError
* When trying to open a directory instead of a file

```pycon



```

## PermissionError
* When trying to open a file without required permissions
* On some systems, if you don't have permission to read a file, you'll can get `FileNotFoundError` instead (OS is hiding the fact that file even exists)

```pycon



```

## Encoding
* By default, text files are opened using `UTF-8` encoding
* You can specify different encoding using `encoding` parameter
* On Windows some apps use `cp1250` or `cp1252` encoding
* Everywhere else `UTF-8` is used
* If app wrote file using certain encoding you must use the same encoding to read it, otherwise you will get `UnicodeDecodeError`
* 99.999% of websites on the internet use `UTF-8` encoding

```pycon



```

## Recap
* `open()` - Opens file for reading or writing
* By default opens file in read text mode
* By default, text files are opened using `UTF-8` encoding
* You can specify different encoding using `encoding` parameter
* `FileNotFoundError` - When file does not exist
* `IsADirectoryError` - When trying to open a directory instead of a file
* `PermissionError` - When trying to open a file without required permissions

```pycon



```

