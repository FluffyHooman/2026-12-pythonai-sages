result = []

for row in DATA['rows']:
    email = row['email']
    username, domain = email.split('@')
    if domain in DOMAINS:
        result.append(email)