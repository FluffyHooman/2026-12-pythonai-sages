---
url: https://python3.info/webapp/rest/versioning.html
---

# REST Versioning
* Always version API
* Have stable API!
* Do not use plural in resources
* Use HTTP Statuses
* Use HTTP Methods

```pycon



```

## Semantic Versioning
* https://semver.org/
* 2.0.0
* MAJOR.MINOR.PATCH
* MAJOR version when you make incompatible API changes,
* MINOR version when you add functionality in a backwards compatible manner, and
* PATCH version when you make backwards compatible bug fixes.
* Additional labels for pre-release and build metadata are available as extensions to the MAJOR.MINOR.PATCH format.

```pycon



```

## API Policy
* Deprecation Policy
* Phasing (sunset date)
* Darkening
* PendingDeprecation
* Deprecated

```pycon



```

## Controlling
* OAuth apps
* Basic Auth
* JWT (bearer)
* Rate limiting (throttling)
* https://api.github.com/users/astromatt/repos

```pycon



```

## How to version API?
* `https://example.com/user/10?api=v2` - Version as a parameter to URL"
* `https://example.com/api/v2/user/10` - API version as a part of URL"
* `https://api.example.com/v2/` - Subdomain+URL"
* `https://api-v2.example.com` - Subdomain"
* `X-API-VERSION: 2` - Version as a custom header with `X-...` prefix"
* `Accept: application/vnd.api.v2` - API version as a custom vendor prefix for `Accept` header"
* `Accept: application/vnd.api.v2;q=0.9,application/vnd.api.v1;q=0.8` - API version negotiation with weights using `Accept` header

```pycon



```

