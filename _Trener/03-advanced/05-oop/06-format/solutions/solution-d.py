class File:
    def __init__(self, size):
        self.size = size

    def __format__(self, unit):
        size = self.size
        match unit:
            case 'b'  | 'bits':       size /= BIT
            case 'B'  | 'bytes':      size /= BYTE
            case 'kB' | 'kilobytes':  size /= KILOBYTE
            case 'MB' | 'megabytes':  size /= MEGABYTE
            case 'GB' | 'gigabytes':  size /= GIGABYTE
        return f'{size:.0f} {unit}'