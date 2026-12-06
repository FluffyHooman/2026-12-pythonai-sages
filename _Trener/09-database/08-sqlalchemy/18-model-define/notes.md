---
url: https://python3.info/database/sqlalchemy/model-define.html
---

# SQLAlchemy Model Define
* Models inherits from `Base`
* Models represents objects in a database
* They are the most important entity in the project

```pycon



```

## Good practices
* Model, View, Controller Pattern (MVC)
* Fat Model, thin controller, thin view (best)
* Thin model, fat controller, thin view (bad)
* Thin model, thin controller, fat view (worst)
* Model name should be the same as database table name

```pycon



```

## Table Specification
* Models uses `__tablename__` class attribute to specify reflected table
* You can use legacy database to work on (database was created in the past

```pycon



```

## Column Specification

```pycon



```

## Initializer
* Initializer is an `__init__()` method
* All models has default initializer method
* You can create initializer explicitly, which will overload the default one

```pycon



```

## Stringification
* `__str__()` method
* `__repr__()` method

```pycon



```

## Create Schema

```pycon



```

## Create Model Instances

```pycon



```

