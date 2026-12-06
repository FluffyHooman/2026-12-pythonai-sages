---
url: https://python3.info/advanced/generator/send.html
---

# Generator Send
* `.send()` method allows to pass value to the generator
* `data = yield` will receive this "sent" value

```pycon



```

## Why Send None?!
* After running you have to send `None` value to begin processing
* Sending anything other will raise `TypeError`

```pycon



```

## Send Upstream Cascade

```pycon



```

