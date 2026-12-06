class Address(models.Model):
    person = models.ForeignKey(verbose_name=_('Person'), to='myapp.Person', on_delete=models.CASCADE, null=True, blank=True)