class Phone(models.Model):
    country_code = models.CharField(verbose_name=_('Country Code'), max_length=4, null=False, blank=False)
    phone_number = models.CharField(verbose_name=_('Phone Number'), max_length=10, null=False, blank=False)

    class Meta:
        app_label = 'myapp'
        verbose_name = _('Phone')
        verbose_name_plural = _('Phones')

    def __str__(self):
        return f'{self.number}'


class Person(models.Model):
    phone = models.OneToOneField(verbose_name=_('Phone'), to='myapp.Person', blank=True, null=True, default=None)