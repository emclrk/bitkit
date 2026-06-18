from .bitstream import Bitstream
import itertools


class ProtocolStructure:
    def __init__(self, descriptors):
        self.descriptors = descriptors

    def __str__(self):
        lines = []
        for field in self.descriptors:
            if field[0] == 'repeat':
                inner = ", ".join(f"{f[0]}({f[1]})" for f in field[2])
                lines.append(f"repeat({field[1]}, [{inner}])")
            else:
                lines.append(f"{field[0]}({field[1]})")
        return " | ".join(lines)

    def summary(self):
        fixed, varying = self._count_bits(self.descriptors)
        print(f"Total: {fixed + varying} bits — {fixed} fixed, {varying} varying")

    def _count_bits(self, descriptors):
        fixed, varying = 0, 0
        for field in descriptors:
            if field[0] == 'fixed':
                fixed += field[1]
            elif field[0] == 'varying':
                varying += field[1]
            elif field[0] == 'repeat':
                inner_fixed, inner_varying = self._count_bits(field[2])
                fixed += field[1] * inner_fixed
                varying += field[1] * inner_varying
        return fixed, varying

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


def infer_structure(entropies):
    descriptors = []
    for is_varying, group in itertools.groupby(entropies, key=lambda e: e > 0):
        field_type = 'varying' if is_varying else 'fixed'
        descriptors.append((field_type, sum(1 for _ in group)))
    return ProtocolStructure(descriptors)
