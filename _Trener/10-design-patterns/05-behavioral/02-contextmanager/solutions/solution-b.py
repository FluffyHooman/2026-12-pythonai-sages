class File:
    BUFFER_LIMIT = 100

    def __init__(self, filename):
        self.filename = filename
        self.buffer = []

    def append(self, string):
        line = string + '\n'
        buffer_size = getsizeof(self.buffer)
        line_size = getsizeof(line)
        if line_size > self.BUFFER_LIMIT:
            raise BufferError('Line is bigger than a buffer limit')
        if buffer_size+line_size > self.BUFFER_LIMIT:
            self.write('a')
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