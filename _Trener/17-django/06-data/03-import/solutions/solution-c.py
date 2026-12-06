for row in DATA:
    email = row.pop('customer')
    customer = Customer.objects.get(email=email)
    address = Address.objects.create(customer=customer, **row)