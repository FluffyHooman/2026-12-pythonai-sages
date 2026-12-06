---
url: https://python3.info/django/api/auth.html
---

# API Auth

```pycon



```

## Authentication
* `from django.contrib.auth import authenticate`
* `authenticate(username, password)`
* Returns valid `user` object or `None`

```pycon



```

## Login
* `from django.contrib.auth import login`
* `login(request, user)`
* Sets session data for authenticated user
* Uses session middleware
* Uses authentication middleware
* Requires `request` object and valid `user` object from `authenticate()`

```pycon



```

## Basic Auth

```pycon



```

