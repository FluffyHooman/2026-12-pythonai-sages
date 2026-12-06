class Person(models.Model):
    firstname = models.CharField(verbose_name=_('Firstname'), max_length=30, default=None, null=True, blank=True)
    lastname = models.CharField(verbose_name=_('Lastname'), max_length=30, null=False, blank=False, db_index=True)

    @property
    def fullname(self):
        return f'{self.first_name} {self.last_name}'