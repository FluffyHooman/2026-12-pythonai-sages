result = (
    Order.objects
    .filter(customer__gender='female')
    .aggregate(total=Sum('products__price'))
)