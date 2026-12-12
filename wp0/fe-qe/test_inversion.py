"""Offline checks of the inversion and the rotation–bend decomposition."""

from pathlib import Path
import unittest

import numpy as np

import gamma
import inversion
import librations
import run


class InversionControl(unittest.TestCase):
    def test_geometry_and_parity(self):
        p = inversion.inversion()
        _, _, xyz = run.structure("MgAlFeH6", *run.START["MgAlFeH6"])
        x = (xyz - xyz[0]).ravel()
        np.testing.assert_allclose(p @ x, x)
        np.testing.assert_allclose(p @ p, np.eye(27))
        q, b = librations.rotations(), inversion.bends()
        np.testing.assert_allclose(p @ q, q)
        np.testing.assert_allclose(p @ b, -b)
        np.testing.assert_allclose(b.T @ b, np.eye(3))
        np.testing.assert_allclose(b[9:].reshape(6, 3, 3).sum(axis=0), 0)
        np.testing.assert_allclose(
            np.einsum("ia,iab->ib", run.AXES, b[9:].reshape(6, 3, 3)), 0
        )

    def test_cubic_blocks_and_full_spectra(self):
        for name in run.START:
            k = librations.force_constants(Path("results"), name)
            full, even, axes = inversion.split(k)
            np.testing.assert_allclose(axes.T @ axes, np.eye(6), atol=1.0e-12)
            if name == "Mg2FeH6":
                np.testing.assert_allclose(even, full, atol=1.0e-12)
            for dyn in (even, full):
                block = inversion.pair(dyn, axes)
                peaks = librations.signed_cm(np.linalg.eigvalsh(block))
                spectrum = librations.signed_cm(np.linalg.eigvalsh(dyn))
                for peak in peaks:
                    self.assertEqual(np.count_nonzero(abs(spectrum - peak) < 1.0e-6), 3)
                coupled = name == "MgAlFeH6" and dyn is full
                expected = 126002.30 if coupled else 0
                self.assertAlmostEqual(
                    abs(block[0, 1]) * gamma.CM**2, expected, delta=0.01
                )
                if name == "MgAlFeH6":
                    low = 162.882 if coupled else 199.636
                    self.assertAlmostEqual(spectrum[0], low, delta=0.001)
                    pair = [325.304, 836.144] if coupled else [365.940, 819.175]
                    np.testing.assert_allclose(peaks, pair, rtol=0, atol=0.001)


if __name__ == "__main__":
    unittest.main()
