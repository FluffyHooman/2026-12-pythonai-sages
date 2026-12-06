class Person(models.Model):
    roles = models.ManyToManyField(verbose_name=_('Roles'), to='myapp.Role', blank=True)