class Person(models.Model):
    email = models.EmailField(verbose_name=_('Email'), unique=True, null=True, blank=True)