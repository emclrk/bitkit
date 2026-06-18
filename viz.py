import numpy as np
import matplotlib.pyplot as plt
from .analysis import get_entropy, positionwise_entropy


def plot_entropy_by_symlen(bitstrs, symlens=range(1, 9), title="Entropy vs Symbol Length"):
    ents = [get_entropy(b, s) for s in symlens for b in bitstrs]
    # average entropy across all bitstreams for each symbol length
    avg_ents = [
        np.mean([get_entropy(b, s) for b in bitstrs]) for s in symlens
    ]
    norm_ents = [e / (s * np.log(2)) for e, s in zip(avg_ents, symlens)]

    fig, ax = plt.subplots()
    ax.plot(list(symlens), norm_ents, marker='o')
    ax.set_xlabel("Symbol length (bits)")
    ax.set_ylabel("Normalized entropy")
    ax.set_title(title)
    ax.set_ylim(0, 1)
    plt.tight_layout()
    plt.show()


def plot_positionwise_entropy(bitstrs, title="Per-bit-position Entropy"):
    ents = positionwise_entropy(bitstrs)
    positions = list(range(len(ents)))

    fig, ax = plt.subplots()
    ax.bar(positions, ents)
    ax.set_xlabel("Bit position")
    ax.set_ylabel("Entropy (nats)")
    ax.set_title(title)
    plt.tight_layout()
    plt.show()


def plot_bit_alignment(bitstrs, title="Bit Alignment"):
    if not bitstrs:
        return
    min_len = min(len(b) for b in bitstrs)
    grid = np.array([[int(b[i]) for i in range(min_len)] for b in bitstrs])

    fig, ax = plt.subplots(figsize=(min(20, min_len / 4), len(bitstrs) * 0.4 + 1))
    ax.imshow(grid, cmap='binary', aspect='auto', interpolation='none')
    ax.set_xlabel("Bit position")
    ax.set_ylabel("Burst")
    ax.set_title(title)
    ax.set_yticks(range(len(bitstrs)))
    plt.tight_layout()
    plt.show()
