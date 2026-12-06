data = []

for user in DATA:
    user = vars(user)  # 1
    groups = user.pop('groups')
    for i, group in enumerate(groups, start=1):
        group = vars(group)  # 2
        for key, value in group.items():
            column_name = f'group{i}_{key}'
            user[column_name] = value
    data.append(user)


result = pd.DataFrame(data)