valid_login = USERNAME in DATA.keys()
valid_password = PASSWORD == DATA.get(USERNAME)

if valid_login and valid_password:
    result = True
else:
    result = False

# %% Alternatively
user = (USERNAME, PASSWORD)

if user in DATA.items():
    result = True
else:
    result = False

# %% Alternatively
if USERNAME in DATA and PASSWORD == DATA[USERNAME]:
    result = True
else:
    result = False

# %% Alternatively
expected_password = DATA.get(USERNAME)

if expected_password == PASSWORD:
    result = True
else:
    result = False