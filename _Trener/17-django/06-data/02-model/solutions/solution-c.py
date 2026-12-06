from django.db import models
from django.utils.translation import gettext_lazy as _


class AddressType(models.TextChoices):
    BILLING = 'billing', _('Billing')
    SHIPPING = 'shipping', _('Shipping')


class Address(models.Model):
    customer = models.ForeignKey(verbose_name=_('Customer'), to='shop.Customer', null=False, blank=False, on_delete=models.CASCADE)
    type = models.CharField(verbose_name=_('Type'), max_length=10, choices=AddressType, default=AddressType.BILLING, null=False, blank=False)
    street = models.CharField(verbose_name=_('Street'), help_text=_('Street name with house and apartment numbers'), max_length=255, null=True, blank=True, default=None)
    city = models.CharField(verbose_name=_('City'), max_length=100, null=True, blank=True, default=None)
    postcode = models.CharField(verbose_name=_('Postcode'), max_length=20, null=True, blank=True, default=None)
    region = models.CharField(verbose_name=_('Region'), max_length=100, null=True, blank=True, default=None)
    country = models.CharField(verbose_name=_('Country'), max_length=100, null=True, blank=True, default=None)

    class Meta:
        app_label = 'shop'
        verbose_name = _('Address')
        verbose_name_plural = _('Addresses')

    def __str__(self):
        return f'{self.customer} {self.type}: {self.street}, {self.city}, {self.country}'