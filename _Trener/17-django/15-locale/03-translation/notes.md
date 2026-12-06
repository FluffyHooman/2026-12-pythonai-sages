---
url: https://python3.info/django/locale/translation.html
---

# Locale Translation
* i18n - Internationalization
* l10n - Localization

```pycon



```

## Gettext
* `.po` files
* `.mo` files
* Using `gettext` in code
* Generating translation files
* Compiling translation files
* Updating translation files

```pycon



```

## Settings
* https://docs.djangoproject.com/en/stable/topics/i18n/

```pycon



```

## Change
* `from django.conf.locale.en import formats as en_formats`

```pycon



```

## Manage
* `python manage.py makemessages -l en`
* `python manage.py compilemessages`

```pycon



```

## Templates
* `{% load i18n %}`
* `{% translate %}`
* `{% blocktranslate %}` and `{% endblocktranslate %}`

```pycon



```

## Files
* `from django.utils.translation import gettext_lazy as _`
* `_('My string to translate')`

```pycon



```

## Poedit

```pycon



```

## Transifex
* https://www.transifex.com/
* `python -m pip install transifex-client`
* `tx push`
* `tx pull`

```pycon



```

## Further Reading
* https://github.com/django/django/blob/master/django/utils/formats.py
* https://github.com/django/django/blob/master/django/conf/locale/pl/formats.py
* https://github.com/django/django/blob/master/django/conf/locale/en/formats.py
* https://github.com/django/django/blob/main/django/conf/locale/hi/formats.py

```pycon



```

