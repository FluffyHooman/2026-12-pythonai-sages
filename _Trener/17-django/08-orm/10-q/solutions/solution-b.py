query = Q(firstname='Mark') | Q(lastname='Melissa')
result = Customer.objects.filter(query)