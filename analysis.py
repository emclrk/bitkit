from .bitstream import Bitstream
import numpy as np
import pylcs

""" Analysis functions for Bitstream objects """


def get_percents(bitstr, symlen):
    counts = get_bit_counts(bitstr, symlen)
    num_syms = sum(counts.values())
    pcts = {}
    for key in counts:
        pcts[key] = counts[key] / num_syms
    return pcts


def accumulate_bit_counts(bitstr, symlen, counts_accumulator):
    syms = [bitstr.bits[i : i + symlen] for i in range(0, len(bitstr), symlen)]
    for sym in syms:
        if len(sym) < symlen:
            continue
        counts_accumulator[sym] = counts_accumulator.get(sym, 0) + 1.0


def get_bit_counts(bitstr, symlen):
    counts = {}
    accumulate_bit_counts(bitstr, symlen, counts)
    return counts


def get_alphabet(bitstrs, symlen):
    counts = {}
    for bitstr in bitstrs:
        accumulate_bit_counts(bitstr, symlen, counts)
    return set(counts.keys())


def get_entropy(bitstr, symlen):
    pcts = get_percents(bitstr, symlen)
    return sum(-p * np.log(p) for p in pcts.values() if p != 0.0)


def get_self_information(bitstr, symlen):
    pcts = get_percents(bitstr, symlen)
    self_info = {k: -np.log(pcts[k]) for k in pcts.keys() if pcts[k] != 0.0}
    return self_info


def find_lcs(bitstrs):
    ## returns string
    if not bitstrs:
        return ""
    elif len(bitstrs) == 1:
        return bitstrs[0].bits
    lcs = bitstrs[0].bits
    for bitstr in bitstrs[1:]:
        s = bitstr.bits
        res = pylcs.lcs_string_idx(lcs, s)
        lcs = "".join([s[i] for i in res if i != -1])
    return lcs


def find_lcs_sequence(bitstrs):
    if not bitstrs:
        return ""
    elif len(bitstrs) == 1:
        return bitstrs[0].bits
    lcs_seq = bitstrs[0].bits
    for bitstr in bitstrs[1:]:
        s = bitstr.bits
        res = pylcs.lcs_sequence_idx(lcs_seq, s)
        lcs_seq = "".join([s[i] for i in res if i != -1])
    return lcs_seq


def find_common_prefix(bitstrs):
    if not bitstrs:
        return ""
    elif len(bitstrs) == 1:
        return bitstrs[0].bits
    prefix = bitstrs[0].bits
    for bitstr in bitstrs[1:]:
        common = ""
        for tup in zip(bitstr.bits, prefix):
            if tup[0] == tup[1]:
                common += tup[0]
            else:
                break
        prefix = common
    return prefix


def positionwise_entropy(bitstrs):
    if not bitstrs:
        return []
    ## truncating to the shortest bit stream
    min_len = min(len(b) for b in bitstrs)
    if min_len == 0:
        raise ValueError
    probs = np.zeros(min_len)
    for bits in bitstrs:
        for idx in range(min_len):
            probs[idx] += int(bits[idx])
    probs /= len(bitstrs)
    ents = [0] * min_len
    ## Binary entropy:
    ## H(X)=-plog(p)-(1-p)log(1-p)
    for idx, p in enumerate(probs):
        if p == 0 or p == 1:
            ents[idx] = 0
        else:
            ents[idx] = -p * np.log(p) - (1-p)*np.log(1-p)
    return ents
