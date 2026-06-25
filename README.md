# bitkit

A Python library for bitstream-level analysis of RF signals, oriented toward binary protocol reverse engineering. Works with any modulation scheme once demodulation and symbol decoding have been done upstream.

## Dependencies

Dependencies are in requirements.txt. Install with `pip install -r requirements.txt`

## Setup

bitkit is not published to PyPI. To use it, place the `bitkit/` directory somewhere on your Python path, or in the same directory as your notebook or script.

## Quick start

```python
import bitkit
from bitkit import analysis, segment, viz

# Load bitstreams from a URH protocol export or a plain text file
bursts = bitkit.load_urh("protocol.proto.xml")
# bursts = bitkit.load_txt("bits.txt")

# Find which bit positions vary across transmissions
entropies = analysis.positionwise_entropy(bursts)
viz.plot_positionwise_entropy(bursts)

# Infer fixed/varying field structure from entropy
structure = segment.infer_structure(entropies)
print(structure)        # fixed(4) | varying(20) | fixed(4) | ...
structure.summary()     # Total: 81 bits — 41 fixed, 40 varying

# Extract only the varying bits from each burst
for burst in bursts:
    print(structure.extract_varying(burst))
```

## Modules

| Module | Contents |
|---|---|
| `bitstream` | `Bitstream` class — wraps a bit string with slicing, symbol splitting, and hex formatting |
| `bitkit_io` | `load_txt`, `load_urh` — load bitstreams from text files or URH XML exports |
| `analysis` | Entropy, symbol counts, LCS, common prefix, positionwise entropy |
| `segment` | `ProtocolStructure`, `infer_structure` — describe and extract protocol fields |
| `viz` | Matplotlib plots for entropy, per-position entropy, and bit alignment grids |

## Running the tests

From the parent directory of `bitkit/`:

```
python bitkit/tests.py
```
