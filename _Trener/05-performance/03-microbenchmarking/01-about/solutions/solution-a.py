result = []
for user in DATA['rows']:
    email = user['email']
    username, domain = email.split('@')
    if domain.endswith(DOMAINS):
        result.append(email)