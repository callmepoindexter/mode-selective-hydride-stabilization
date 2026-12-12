"""Resolve Γ librations and repeat with the third site's cation mass exchanged."""
import argparse
import csv
from pathlib import Path

import numpy as np

import gamma
import run


def force_constants(root, name):
    """Rebuild the unweighted Γ force constants from the distributed tables."""
    text = (root / f"{name}.in").read_text()
    pos = text.split("ATOMIC_POSITIONS angstrom\n")[1].splitlines()
    a = 2*float(pos[0].split()[1])
    d = float(pos[3].split()[1]) - a/2
    if text != run.pw_input(name, a, d, k=17, save=True):
        raise ValueError(f"Unexpected {name} geometry or atom order")
    with (root / "forces_eV_A.csv").open() as stream:
        forces = {r["run"]: np.array([float(r[f"{axis}{i}"])
                  for i in range(1, 10) for axis in "xyz"])
                  for r in csv.DictReader(stream) if r["compound"] == name}
    columns = {3*i+j: (forces[tag[:-1]+"m"] - forces[tag])/(2*x)
               for tag, (i,j,x) in run.displacements(name) if x > 0}
    return gamma._reconstruct(list(gamma._operations(name, a, d)), columns)


def rotations():
    """Orthonormal columns for small rigid FeH₆ rotations, equal H masses."""
    q = np.zeros((27, 3))
    # Around each axis four H sites move by unit distances and two stay fixed.
    for i, axis in enumerate(np.eye(3)):
        q[9:, i] = np.cross(axis, run.AXES).ravel()/2
    return q


def signed_cm(x):
    return np.sign(x)*np.sqrt(np.abs(x))*gamma.CM


def analyze(k, site_mass):
    masses = [run.POT["Fe"][0], run.POT["Mg"][0], site_mass] + [run.POT["H"][0]]*6
    _, _, optical, dyn = gamma._optical(k, masses)
    eig, modes = np.linalg.eigh(dyn)
    rot = optical.T @ rotations()
    # The constrained curvature is isotropic for both cubic cells.
    block = rot.T @ dyn @ rot
    curvature = np.trace(block)/3
    if not np.allclose(block, curvature*np.eye(3), atol=1.e-10, rtol=1.e-10):
        raise ValueError("Anisotropic libration block in a cubic cell")
    freq = signed_cm(eig)
    # Sum over each degenerate multiplet so rotating its eigenvectors has no effect.
    groups = []
    for ix in np.split(np.arange(len(eig)), np.flatnonzero(np.diff(freq) > 1.e-5)+1):
        v = modes[:, ix]
        h_fraction = np.sum((optical[9:] @ v)**2)/len(ix)
        rot_share = np.sum((rot.T @ v)**2)/3
        groups.append((len(ix), freq[ix].mean(), h_fraction, rot_share))
    return signed_cm(curvature), groups


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?", default=Path("results"))
    root = parser.parse_args().results
    for name in run.START:
        k = force_constants(root, name)
        for site in ("Mg", "Al"):
            rigid, groups = analyze(k, run.POT[site][0])
            print(f"{name}  site 3 mass = {site}  rigid libration = {rigid:.3f} cm^-1")
            print("   n      cm^-1   H fraction  libration share")
            for n, freq, h, share in groups:
                print(f"{n:4d}  {freq:9.3f}  {h:11.6f}  {share:15.6f}")
