class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname

    def __format__(self, format_spec):
        match format_spec:
            case 'fullname': return f'{self.firstname} {self.lastname}'
            case 'gdpr': return f'{self.firstname} {self.lastname[0]}.'