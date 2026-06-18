class Bitstream:
    def __init__(self, bitstring):
        self.bits = bitstring

    def __len__(self):
        return len(self.bits)

    def __getitem__(self, key):
        if isinstance(key, slice):
            return Bitstream(self.bits[key])
        else:
            return self.bits[key]

    def __repr__(self):
        return self.bits

    def symbols(self, n):
        return [self.bits[i : i + n].ljust(n, '0') for i in range(0, len(self.bits), n)]

    def to_hex(self, n):
        return [format(int(chunk, 2), 'X') for chunk in self.symbols(n)]
