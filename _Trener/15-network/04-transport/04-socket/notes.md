---
url: https://python3.info/network/transport/socket.html
---

# Transport Socket

```pycon



```

## ``socket``

```pycon



```

## Protocols
* IPv4 - `socket.AF_INET`
* IPv6 - `socket.AF_INET6`
* UDP - `socket.SOCK_DGRAM`
* TCP - `socket.SOCK_STREAM`
* Broadcast - `socket.SO_BROADCAST`

```pycon



```

## API
* The `bufsize` argument of 1024 used above is the maximum amount of data to be received at once
* `accept()`, `connect()`, `send()`, and `recv()` are blocking
* Blocking calls have to wait on system calls (I/O) to complete before they can return a value

```pycon



```

## TCP

```pycon



```

## UDP

```pycon



```

## Multicast

```pycon



```

## ``socketserver``

```pycon



```

## Asynchronous

```pycon



```

