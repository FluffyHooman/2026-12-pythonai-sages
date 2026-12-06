---
url: https://python3.info/webapp/rest/identifier.html
---

# REST Identifier
* URN - name (i.e. book title)
* URI - resource (i.e. one particular unit of book with that title)
* URL - location (i.e. where to get it)
* Locators are also identifiers, so every URL is also a URI
* There are URIs which are not URLs

```pycon



```

## URI
* URI - Uniform Resource Identifier
* URI - resource (i.e. one particular unit of book with that title)
* Example: `https://example.com/path/resource.txt#fragment`
* Example: `//example.com/path/resource.txt`
* Example: `/path/resource.txt`
* Example: `path/resource.txt`
* Example: `../resource.txt`
* Example: `./resource.txt`
* Example: `resource.txt`
* Example: `#fragment`

```pycon



```

## URN
* URN - Uniform Resource Name
* URN - name (i.e. book title)
* It says what is it, but not where to get it
* Example: `urn:isbn:9788395718625` - Python - from None to AI book, identified by its book number.
* Example: `urn:issn:0167-6423` - The scientific journal Science of Computer Programming, identified by its serial number.
* Example: `urn:uuid:6e8bc430-9c3a-11d9-9669-0800200c9a66` - A version 1 UUID.

```pycon



```

## URL
* URL - Uniform Resource Locator
* URL - location (i.e. where to get it)
* Example: `https://alice:secret@example.com:8000/search?q=security&order=asc#first`
* Example: `ldap://[2001:db8::7]/c=GB?objectClass?one`
* Example: `mailto:alice@example.com`
* Example: `news:comp.infosystems.www.servers.unix`
* Example: `tel:+1-234-567-8910`
* Example: `ftp://192.168.1.1:23`
* Example: `urn:oasis:names:specification:docbook:dtd:xml:4.1.2`

```pycon



```

## Good Practice
* Use public and private identifiers
* Public identifiers should be used in URLs
* Public identifiers: unique, persistent, resolvable, non-guessable, non-sequential
* Private identifiers should be used in the database
* You can use UUID for public identifiers
* You can use auto-incrementing integer for private identifiers

```pycon



```

