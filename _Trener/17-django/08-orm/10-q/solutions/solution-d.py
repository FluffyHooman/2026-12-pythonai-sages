query = ~Q(firstname='Mark')
result = Customer.objects.filter(query)