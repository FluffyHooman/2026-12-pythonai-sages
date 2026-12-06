mark = Q(firstname='Mark') & Q(lastname='Watney')
melissa = Q(firstname='Melissa') & Q(lastname='Lewis')
query = ~(mark | melissa)

result = Customer.objects.filter(query)