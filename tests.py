from bitkit import Bitstream
from bitkit.analysis import find_common_prefix, find_lcs, find_lcs_sequence, positionwise_entropy
from bitkit.segment import ProtocolStructure, infer_structure
import numpy as np

def test_find_common_prefix():
    # All bits match but second string is shorter than first.
    # Common prefix should be "101", not "10110".
    a = Bitstream("10110")
    b = Bitstream("101")
    assert find_common_prefix([a, b]) == "101", f"got {find_common_prefix([a, b])}"

    # No common prefix at all
    a = Bitstream("101")
    b = Bitstream("010")
    assert find_common_prefix([a, b]) == "", f"got {find_common_prefix([a, b])}"

    # Full match
    a = Bitstream("101")
    b = Bitstream("101")
    assert find_common_prefix([a, b]) == "101", f"got {find_common_prefix([a, b])}"

    # Empty list
    assert find_common_prefix([]) == ""

    # Single element
    a = Bitstream("101")
    assert find_common_prefix([a]) == "101"

    # More than two strings
    a = Bitstream("11001")
    b = Bitstream("11010")
    c = Bitstream("11100")
    assert find_common_prefix([a, b, c]) == "11", f"got {find_common_prefix([a, b, c])}"


def test_find_lcs():
    # Empty list
    assert find_lcs([]) == ""
    assert find_lcs_sequence([]) == ""


def test_positionwise_entropy():
    # All fixed bits — entropy should be 0 everywhere
    a = Bitstream("1010")
    b = Bitstream("1010")
    c = Bitstream("1010")
    result = positionwise_entropy([a, b, c])
    assert all(e == 0 for e in result), f"got {result}"

    # All varying bits — maximum binary entropy (log(2)) everywhere
    a = Bitstream("0000")
    b = Bitstream("1111")
    result = positionwise_entropy([a, b])
    assert all(abs(e - np.log(2)) < 1e-9 for e in result), f"got {result}"

    # Truncation — result length should match shortest bitstream
    a = Bitstream("10110")
    b = Bitstream("101")
    result = positionwise_entropy([a, b])
    assert len(result) == 3, f"got length {len(result)}"

    # Empty list
    assert positionwise_entropy([]) == []


def test_protocol_structure():
    # Basic fixed/varying extraction
    s = ProtocolStructure([('fixed', 2), ('varying', 3), ('fixed', 1)])
    result = s.extract_varying(Bitstream("101011"))
    assert result.bits == "101", f"got {result.bits}"

    # All varying
    s = ProtocolStructure([('varying', 4)])
    result = s.extract_varying(Bitstream("1011"))
    assert result.bits == "1011", f"got {result.bits}"

    # All fixed
    s = ProtocolStructure([('fixed', 4)])
    result = s.extract_varying(Bitstream("1011"))
    assert result.bits == "", f"got {result.bits}"

    # Repeat
    s = ProtocolStructure([('repeat', 3, [('fixed', 1), ('varying', 1)])])
    result = s.extract_varying(Bitstream("101111"))
    assert result.bits == "011", f"got {result.bits}"

    # Mixed prefix, repeat, and trailer — matches garage door A burst structure shape
    # structure: fixed(2) + varying(1) + repeat(2, [fixed(2), varying(2)]) + fixed(1) = 12 bits
    # varying bits: pos 2="1", pos 5-6="10", pos 9-10="11" -> "11011"
    s = ProtocolStructure([
        ('fixed', 2),
        ('varying', 1),
        ('repeat', 2, [('fixed', 2), ('varying', 2)]),
        ('fixed', 1)
    ])
    result = s.extract_varying(Bitstream("001001000110"))
    assert result.bits == "11011", f"got {result.bits}"


def test_infer_structure():
    # Fixed then varying then fixed
    entropies = [0, 0, 0.5, 0.5, 0.5, 0, 0]
    s = infer_structure(entropies)
    assert s.descriptors == [('fixed', 2), ('varying', 3), ('fixed', 2)], f"got {s.descriptors}"

    # All fixed
    entropies = [0, 0, 0]
    s = infer_structure(entropies)
    assert s.descriptors == [('fixed', 3)], f"got {s.descriptors}"

    # All varying
    entropies = [0.5, 0.5, 0.5]
    s = infer_structure(entropies)
    assert s.descriptors == [('varying', 3)], f"got {s.descriptors}"

    # Alternating — each position its own field
    entropies = [0, 0.5, 0, 0.5]
    s = infer_structure(entropies)
    assert s.descriptors == [('fixed', 1), ('varying', 1), ('fixed', 1), ('varying', 1)], f"got {s.descriptors}"

    # Inferred structure correctly extracts varying bits
    entropies = [0, 0, 0.5, 0.5, 0.5, 0, 0]
    s = infer_structure(entropies)
    result = s.extract_varying(Bitstream("1010110"))
    assert result.bits == "101", f"got {result.bits}"


if __name__ == '__main__':
    test_find_common_prefix()
    test_find_lcs()
    test_positionwise_entropy()
    test_protocol_structure()
    test_infer_structure()
    print("All tests passed")
