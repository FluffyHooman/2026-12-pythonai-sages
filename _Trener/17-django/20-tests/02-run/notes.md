---
url: https://python3.info/django/tests/run.html
---

# Tests Run
* https://docs.djangoproject.com/en/stable/topics/testing/overview/
* App must be in `settings.INSTALLED_APPS`
* All Django tests run always with `DEBUG=False`

```pycon



```

## Run All
* `python manage.py test --parallel`

```pycon



```

## Run Package
* `python manage.py test shop`

```pycon



```

## Run Module
* `python manage.py test shop.tests`

```pycon



```

## Run TestCase
* `python manage.py test shop.tests.CustomerTests`

```pycon



```

## Run UnitTest
* `python manage.py test shop.tests.CustomerTests.test_customer_create`

```pycon



```

## Verbose

```pycon



```

