"""Harmonic Γ modes of the nine-atom primitive cell, without LO–TO correction.

Signed negative wavenumbers denote imaginary modes. This single wave vector
cannot establish dynamical stability throughout the Brillouin zone.
"""
from pathlib import Path
import re

import numpy as np
import spglib

import run

if hasattr(spglib, "error") and hasattr(spglib.error, "OLD_ERROR_HANDLING"):
    spglib.error.OLD_ERROR_HANDLING = False

# sqrt(eV / Å² / u) to cm⁻¹, using c in cm/s and atomic mass unit in kg.
CM = np.sqrt(1.602176634e-19 / (1.e-20 * 1.66053906892e-27)) / (2*np.pi*2.99792458e10)


def _operations(name, a, d):
    elements, cell, xyz = run.structure(name, a, d)
    frac = xyz @ np.linalg.inv(cell)
    species = np.array([elements.index(s)+1 for s in elements])
    group = spglib.get_symmetry_dataset((cell, frac, species), symprec=1.e-5)
    expected = {"Mg2FeH6": (225, 48), "MgAlFeH6": (216, 24)}[name]
    if group is None or (group.number, len(group.rotations)) != expected:
        raise ValueError(f"Unexpected symmetry for {name}")
    for rotation, shift in zip(group.rotations, group.translations):
        delta = (frac @ rotation.T + shift)[:, None, :] - frac
        match = np.max(np.abs(delta-np.rint(delta)), axis=2) < 1.e-7
        perm = match.argmax(axis=1)
        if (not np.all(match.sum(axis=1) == 1) or len(set(perm)) != len(elements)
                or not np.array_equal(species, species[perm])):
            raise ValueError("Invalid symmetry permutation")
        cart = cell.T @ rotation @ np.linalg.inv(cell.T)
        q = np.rint(cart)
        if not np.allclose(cart, q, atol=1.e-8, rtol=0) or not np.array_equal(q.T @ q, np.eye(3)):
            raise ValueError("Expected cubic signed Cartesian permutation")
        yield np.kron(np.eye(len(elements))[:, perm], q)


def _reconstruct(ops, columns):
    # Only measured columns contribute to each symmetry average.
    measured = np.zeros((27, 27))
    measured[:, list(columns)] = np.column_stack(list(columns.values()))
    weights = np.zeros(27)
    total = np.zeros_like(measured)
    for u in ops:
        total += u @ measured @ u.T
        weights += np.abs(u[:, list(columns)]).sum(axis=1)
    if np.any(weights == 0):
        raise ValueError("Displacements do not span Γ under the point group")
    return total / weights


def _optical(k, masses):
    # Enforce the acoustic sum rule before mass weighting. Remove exactly
    # the uniform translations, even when an optical mode is unstable.
    t = np.tile(np.eye(3), (len(masses), 1))
    p = np.eye(len(k)) - t @ t.T / len(masses)
    corrected = p @ ((k + k.T)/2) @ p
    root = np.sqrt(np.repeat(masses, 3))
    dyn = corrected / np.outer(root, root)
    optical = np.linalg.qr(root[:, None] * t, mode="complete")[0][:, 3:]
    return t, corrected, optical, optical.T @ dyn @ optical


def _spectrum(k, masses):
    t, corrected, _, reduced = _optical(k, masses)
    eig = np.linalg.eigvalsh(reduced)
    return dict(reciprocity_eV_A2=float(np.max(np.abs(k-k.T))),
                acoustic_eV_A2=float(np.max(np.abs(k@t))),
                correction_eV_A2=float(np.max(np.abs(corrected-k))),
                optical_cm1=(np.sign(eig)*np.sqrt(np.abs(eig))*CM).tolist())


def gamma(work, name, a, d):
    """Read ± displacements in run.displacements and return 24 optical modes."""
    ops = list(_operations(name, a, d))
    elements, _, _ = run.structure(name, a, d)
    forces = {}
    step = .015
    for tag, (i, axis, dx) in run.displacements(name):
        folder = Path(work) / f"{name}_{tag}"
        inp = folder/"scf.in"
        if inp.exists() and inp.read_text() != run.pw_input(name, a, d, displacement=(i, axis, dx)):
            raise ValueError(f"Input mismatch in {folder}")
        out = (folder/"scf.out").read_text()
        run.parse(out)
        f = np.array(re.findall(r"force =\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", out), float)
        forces[3*i+axis, dx] = f.ravel() * run.RY / run.BOHR
    columns = {j: (forces[j, -step]-forces[j, step]) / (2*step) for j, dx in forces if dx > 0}
    k = _reconstruct(ops, columns)
    return dict(spacegroup=225 if name == "Mg2FeH6" else 216, operations=len(ops),
                displacement_A=step, **_spectrum(k, [run.POT[s][0] for s in elements]))
