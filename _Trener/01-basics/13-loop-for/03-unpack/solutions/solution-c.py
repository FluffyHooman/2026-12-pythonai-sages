result = []

for fname, lname, email in data:
    username, domain = email.split('@')
    if domain in DOMAINS:
        result.append(email)