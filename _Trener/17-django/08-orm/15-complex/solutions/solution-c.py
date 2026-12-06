result = (
    Order
    .objects
    .values(country=F('customer__addresses__country'))
    .annotate(count=Count('id'))
    .order_by('-count')
    .first()
)