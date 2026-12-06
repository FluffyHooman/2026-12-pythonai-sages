class File:
    def __init__(self, filename):
        self.filename = filename
        self.buffer = []

    def append(self, string):
        line = string + '\n'
        self.buffer.append(line)

    def write(self, mode='w'):
        with open(self.filename, mode) as file:
            file.writelines(self.buffer)
        self.buffer.clear()

    def __enter__(self):
        self.write(mode='w')
        return self

    def __exit__(self, *args):
        self.write(mode='a')