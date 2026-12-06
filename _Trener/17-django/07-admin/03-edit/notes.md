---
url: https://python3.info/django/admin/edit.html
---

# Admin Edit
* Change Form customization in Django Admin
* `exclude`
* `readonly_fields`
* `radio_fields`
* `autocomplete_fields`
* `fieldsets`

```pycon



```

## exclude

```pycon



```

## readonly_fields

```pycon



```

## radio_fields
* `radio_fields = {'fieldname': ...}`
* `admin.VERTICAL`
* `admin.HORIZONTAL`
* Must be a `ForeignKey` or has `choices` defined
* Not working with `BooleanFields`, unless you define `choices` manually

```pycon



```

## autocomplete_fields

```pycon



```

## fieldsets
* list[tuple[str, dict]]

```pycon



```

