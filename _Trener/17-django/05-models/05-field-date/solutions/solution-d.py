class Person(models.Model):
    modified_date = models.DateTimeField(verbose_name=_('Modified Date'), auto_now=True, null=True, blank=True, default=None)