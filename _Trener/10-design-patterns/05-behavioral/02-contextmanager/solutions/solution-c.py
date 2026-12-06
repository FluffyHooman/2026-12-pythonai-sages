class File:
    AUTOSAVE_SECONDS = 1.0

    def __init__(self, filename):
        self.filename = filename
        self.buffer = []
        self.timer = None

    def append(self, string):
        line = string + '\n'
        self.buffer.append(line)

    def write(self, mode='a'):
        with open(self.filename, mode) as file:
            file.writelines(self.buffer)
        self.buffer.clear()
        self.timer_start()

    def timer_start(self):
        if self.timer:
            self.timer.cancel()
        self.timer = Timer(self.AUTOSAVE_SECONDS, self.write)
        self.timer.start()

    def __enter__(self):
        self.write(mode='w')
        return self

    def __exit__(self, *args):
        self.write(mode='a')
        self.timer.cancel()