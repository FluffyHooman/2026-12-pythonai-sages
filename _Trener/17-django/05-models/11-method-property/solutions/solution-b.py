class Person(models.Model):
    birthdate = models.DateField(verbose_name=_('Birthdate'), null=True, blank=True, default=None)

    @property
    def fullname(self):
        return f'{self.first_name} {self.last_name}'