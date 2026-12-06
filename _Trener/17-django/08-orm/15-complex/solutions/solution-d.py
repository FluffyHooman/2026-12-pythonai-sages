result = (
    Order
    .objects
    .values(country=F('customer__addresses__country'))
    .annotate(total=Sum('products__price'))
    .order_by('-total')
    .first()
)