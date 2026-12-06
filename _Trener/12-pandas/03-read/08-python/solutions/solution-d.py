data = []

for user in DATA:
    groups = user.pop('groups')
    for i, group in enumerate(groups, start=1):
        for field,value in group.items():
            column_name = f'group{i}_{field}'
            user[column_name] = value
    data.append(user)


result = pd.DataFrame(data)