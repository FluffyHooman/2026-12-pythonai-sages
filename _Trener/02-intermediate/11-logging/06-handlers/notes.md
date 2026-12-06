---
url: https://python3.info/intermediate/logging/handlers.html
---

# Logging Handlers
* Stdout and Stderr
* File
* Network
* System Log
* Memory
* Dummy

```pycon



```

## Stdout and Stderr
* `StreamHandler` - instances send messages to streams (file-like objects).

```pycon



```

## File
* `FileHandler` - Output to file
* `TimedRotatingFileHandler` - Output to file with rotation based on time
* `RotatingFileHandler` - Output to file with rotation based on file size
* `WatchedFileHandler` - Output to file with monitoring for external changes

```pycon



```

## Network
* `SocketHandler` - Output to TCP/IP socket
* `DatagramHandler` - Output to UDP socket
* `HTTPHandler` - Output to HTTP server
* `SMTPHandler` - Output to email address via SMTP

```pycon



```

## System Log
* `SysLogHandler` - Output to Unix syslog daemon
* `NTEventLogHandler` - Output to Windows event log

```pycon



```

## Memory
* `MemoryHandler` - Output to memory buffer
* `QueueHandler` - Output to queue

```pycon



```

## Dummy
* `NullHandler` - Do not display output

```pycon



```

## Log Colors

```pycon



```

## Datetime Conversion
* Server has different timezone than the users
* Server timezone is UTC
* User timezone is (e.g. Poland)

```pycon



```

## Further Reading
* https://docs.python.org/3/library/logging.handlers.html#module-logging.handlers

```pycon



```

