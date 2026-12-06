---
url: https://python3.info/django/models/method-clean.html
---

# Models Method Clean
* `Model.clean_fields()` - Validate the model fields
* `Model.clean()` - Validate the model as a whole
* `Model.validate_unique()` - Validate the field uniqueness
* `Model.validate_constraints()` - Validate the constraints
* https://docs.djangoproject.com/en/stable/ref/models/instances/#validating-objects
* `Model.full_clean(), and `Model.clean()` methods are not invoked when you call your model's `save()` method, you need to call it manually before saving the model instance.

```pycon



```

## Clean
* This method should be used to provide custom model validation, and to modify attributes on your model if desired.
* Model's `.clean()` method is not invoked when you call your model's `.save()` method.

```pycon



```

