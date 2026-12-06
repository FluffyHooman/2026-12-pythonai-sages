class Person(models.Model):
    username = models.SlugField(verbose_name=_('Username'))

    def save(self, *args, **kwargs):
        fname = self.firstname[0] if self.firstname else ''
        lname = self.lastname
        self.username = f'{fname}{lname}'.lower()
        return super().save(*args, **kwargs)