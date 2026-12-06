class Email:
    recipient: str
    sender: str
    subject: str
    body: str

    def __init__(self):
        self.recipient = None
        self.sender = None
        self.subject = None
        self.body = None

    def with_recipient(self, recipient):
        self.recipient = recipient
        return self

    def with_sender(self, sender):
        self.sender = sender
        return self

    def with_subject(self, subject):
        self.subject = subject
        return self

    def with_body(self, body):
        self.body = body
        return self