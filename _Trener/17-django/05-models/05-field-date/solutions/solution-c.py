class Person(models.Model):
    created_date = models.DateTimeField(verbose_name=_('Created Date'), auto_now_add=True, null=True, blank=True, default=None)