header, *rows = DATA

result = []
for *name, email in rows:
    if email.endswith(DOMAINS):
        result.append(email)