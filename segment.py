from bitstream import Bitstream


class ProtocolStructure:
    def __init__(self, descriptors):
        self.descriptors = descriptors

    def extract_varying(self, bitstream):
        bits, _ = self._apply(self.descriptors, bitstream.bits, 0)
        return Bitstream(bits)

    def _apply(self, descriptors, bits, pos):
        extracted = ""
        for field in descriptors:
            if field[0] == 'fixed':
                pos += field[1]
            elif field[0] == 'varying':
                extracted += bits[pos : pos + field[1]]
                pos += field[1]
            elif field[0] == 'repeat':
                _, count, inner = field
                for _ in range(count):
                    inner_bits, pos = self._apply(inner, bits, pos)
                    extracted += inner_bits
        return extracted, pos
