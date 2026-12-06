---
url: https://python3.info/intermediate/pathlib/stat.html
---

# Pathlib Stat
* `Path.stat()` - Get file or directory status information

```pycon



```

## Stat

```pycon



```

## Owner
* `st_uid` - user ID of the owner
* `st_gid` - group ID of the owner

```pycon



```

## Permissions
* `st_mode` - file type and permissions
* `oct(st_mode)` - octal representation of the file type and permissions
* `oct(st_mode)[-3:]` - octal representation of the permissions only
* `*_, user, group, others = oct(result.st_mode)`

```pycon



```

## Dates
* `st_atime` - last access time
* `st_mtime` - last modification time
* `st_ctime` - last metadata change time (on Unix) or creation time (on Windows)
* `datetime.fromtimestamp(timestamp, tz=timezone.utc)` - convert timestamp to UTC datetime

```pycon



```

