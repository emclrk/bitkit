from bitstream import Bitstream
from analysis import find_common_prefix, find_lcs, find_lcs_sequence, positionwise_entropy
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


if __name__ == '__main__':
    test_find_common_prefix()
    test_find_lcs()
    test_positionwise_entropy()
