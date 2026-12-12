"""Test which harmonic Γ couplings require loss of inversion at fixed masses."""

import argparse
from pathlib import Path

import numpy as np

import gamma
import librations
import run


def inversion():
    # Invert through Fe. A polar displacement changes sign and the sites swap.
    partners = [0, 2, 1, 6, 7, 8, 3, 4, 5]
    return -np.kron(np.eye(9)[partners], np.eye(3))


def bends():
    """For the x column, both ±y H move along +x and both ±z H along −x."""
    b = np.zeros((9, 3, 3))
    for i in range(3):
        for offset in (3, 6):  # positive and negative H axes
            b[offset + (i + 1) % 3, i, i] = 0.5
            b[offset + (i + 2) % 3, i, i] = -0.5
    return b.reshape(27, 3)


def split(k):
    # Equal cation masses make inversion preserve the optical subspace.
    masses = [run.POT[s][0] for s in ["Fe", "Mg", "Mg"] + ["H"] * 6]
    _, _, optical, dyn = gamma._optical(k, masses)
    parity = optical.T @ inversion() @ optical
    even = (dyn + parity @ dyn @ parity.T) / 2
    axes = optical.T @ np.column_stack((librations.rotations(), bends()))
    return dyn, even, axes


def pair(dyn, axes):
    """Verify closure and three equivalent copies of the same two-mode block."""
    block = (axes.T @ dyn @ axes).reshape(2, 3, 2, 3)
    pair_block = np.trace(block, axis1=1, axis2=3) / 3
    if not np.allclose(
        dyn @ axes, axes @ np.kron(pair_block, np.eye(3)), rtol=1.0e-10, atol=1.0e-10
    ):
        raise ValueError("Rotation and bend do not form a closed cubic block")
    return pair_block


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?", default=Path("results"))
    root = parser.parse_args().results
    print(
        "matrix       terms    lowest     pair 1     pair 2 (cm^-1)  |coupling| (cm^-2)"
    )
    for name in run.START:
        full, even, axes = split(librations.force_constants(root, name))
        for label, dyn in (("even", even), ("full", full)):
            block = pair(dyn, axes)
            low = librations.signed_cm(np.linalg.eigvalsh(dyn)[0])
            x, y = librations.signed_cm(np.linalg.eigvalsh(block))
            coupling = abs(block[0, 1]) * gamma.CM**2
            print(
                f"{name:12} {label:5} {low:9.3f} {x:10.3f} {y:10.3f} {coupling:20.2f}"
            )
