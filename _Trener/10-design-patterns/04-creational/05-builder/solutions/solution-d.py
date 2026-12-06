class Email:
    recipient: str
    sender: str
    subject: bytes
    body: bytes
    attachment: bytes

    def __init__(self):
        self.recipient = None
        self.sender = None
        self.subject = None
        self.body = None
        self.attachment = None

    def with_recipient(self, recipient, pattern=r'^[a-z]+@example.com$'):
        if not re.match(pattern, recipient):
            raise ValueError('Invalid recipient')
        self.recipient = recipient
        return self

    def with_sender(self, sender, pattern=r'^[a-z]+@example.com$'):
        if not re.match(pattern, sender):
            raise ValueError('Invalid sender')
        self.sender = sender
        return self

    def with_subject(self, subject):
        self.subject = subject.encode('utf-8')
        return self

    def with_body(self, body):
        self.body = body.encode('utf-8')
        return self

    def with_attachment(self, attachment):
        self.attachment = b64encode(attachment)
        return self