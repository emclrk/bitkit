from .bitstream import Bitstream
import xml.etree.ElementTree as ET


def load_txt(filepath):
    """Load a plain text file with one bit string per line."""
    with open(filepath) as f:
        bitstrs = [Bitstream(line.strip()) for line in f.readlines() if line.strip()]
    return bitstrs


def load_urh(filepath):
    """Load a URH protocol XML export and return one Bitstream per message."""
    tree = ET.parse(filepath)
    messages = tree.getroot().findall('./messages/message')
    bitstrs = [Bitstream(msg.get('bits')) for msg in messages]
    return bitstrs
