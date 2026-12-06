from django.core.validators import MinLengthValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class Gender(models.TextChoices):
    MALE = 'male', _('Male')
    FEMALE = 'female', _('Female')
    OTHER = 'other', _('Other')


class Customer(models.Model):
    firstname = models.CharField(verbose_name=_('First Name'), max_length=30, validators=[MinLengthValidator(2)], null=True, blank=True, default=None)
    lastname = models.CharField(verbose_name=_('Last Name'), max_length=30, validators=[MinLengthValidator(2)], null=True, blank=True, default=None)
    birthdate = models.DateField(verbose_name=_('Birthdate'), null=True, blank=True, default=None)
    gender = models.CharField(verbose_name=_('Gender'), max_length=10, choices=Gender, null=True, blank=True, default=None)
    tax_number = models.CharField(verbose_name=_('Tax number'), max_length=15, help_text=_('Tax Identification Number'), null=True, blank=True, default=None)
    email = models.EmailField(verbose_name=_('Email'), unique=True, db_index=True, null=False, blank=False)
    phone = models.CharField(verbose_name=_('Phone'), max_length=20, help_text=_('Phone number with country code'), null=True, blank=True, default=None)
    image = models.ImageField(verbose_name=_('Image'), upload_to='images/', null=True, blank=True, default=None)
    is_verified = models.BooleanField(verbose_name=_('Is verified?'), null=False, blank=False, default=False)

    class Meta:
        app_label = 'shop'
        verbose_name = _('Customer')
        verbose_name_plural = _('Customers')

    def __str__(self):
        return f'{self.firstname} {self.lastname}'