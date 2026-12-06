query = Q(firstname='Mark') & Q(lastname='Watney')
result = Customer.objects.filter(query)