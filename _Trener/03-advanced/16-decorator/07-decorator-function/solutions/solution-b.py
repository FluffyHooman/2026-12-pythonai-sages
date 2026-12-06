def can_login(func):
    def wrapper(users):
        for user in users:
            if not user['is_staff']:
                username = user['username']
                raise PermissionError(f'{username} is not a staff')
        return func(users)
    return wrapper