---
url: https://python3.info/django/manage/locale.html
---

# Manage Translation
* `python manage.py makemessages -l en`
* `python manage.py compilemessages`
* `locale` directory
* `.po` and `.mo` files

```pycon



```

## Gettext
* `.po` files
* `.mo` files
* Using `gettext` in code
* Generating translation files
* Compiling translation files
* Updating translation files
* `gettext`
* `from django.utils.translation import gettext_lazy as _`
* `_('string')`
* `{% blocktranslate %}` and `{% endblocktranslate %}`
* `{% translate "string" %}`
* `LANGUAGE_CODE = 'en-us'`
* `USE_I18N = True`
* `django.middleware.locale.LocaleMiddleware`

```pycon



```

## i18n - internationalization
* https://docs.djangoproject.com/en/stable/topics/i18n/
* `from django.utils.translation import gettext_lazy as _`
* `{% blocktranslate %}` and `{% endblocktranslate %}`
* `{% translate %}`
* `python manage.py makemessages -l en`
* `python manage.py compilemessages`
* transifex-client
* gettext
* poedit
* ChatGPT
* Github Copilot

```pycon



```

## Locale Directory

```pycon



```

## Make Messages

```pycon



```

## Compile Messages

```pycon



```

