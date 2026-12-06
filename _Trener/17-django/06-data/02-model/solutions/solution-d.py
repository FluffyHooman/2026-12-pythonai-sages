from django.db import models
from django.utils.translation import gettext_lazy as _


class Product(models.Model):
    barcode = models.CharField(verbose_name=_('Barcode'), max_length=13, help_text=_('EAN-13 format'), null=True, blank=True, default=None)
    name = models.CharField(verbose_name=_('Name'), max_length=255, null=False, blank=False)
    price = models.DecimalField(verbose_name=_('Price'), max_digits=10, decimal_places=2, null=True, blank=True, default=None)

    class Meta:
        app_label = 'shop'
        verbose_name = _('Product')
        verbose_name_plural = _('Products')

    def __str__(self):
        return f'{self.name} ({self.barcode}) - {self.price} PLN'