from django.db import models
from django.utils.translation import gettext_lazy as _


class Order(models.Model):
    customer = models.ForeignKey(verbose_name=_('Customer'), to='shop.Customer', on_delete=models.SET_NULL, null=True, blank=True, default=None)
    products = models.ManyToManyField(verbose_name=_('Products'), to='shop.Product', blank=True, default=None)

    class Meta:
        app_label = 'shop'
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')

    def __str__(self):
        return f'Order {self.pk} for {self.customer}'