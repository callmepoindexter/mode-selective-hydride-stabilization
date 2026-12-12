"""Check the shared data without a QE installation, network or raw wavefunctions."""
import csv
from pathlib import Path
import unittest

import numpy as np

import gamma
import librations
import run

ROOT = Path(__file__).resolve().parent/"results"


def rows(name,compound):
    with (ROOT/(name+".csv")).open() as stream:
        return [x for x in csv.DictReader(stream) if x["compound"]==compound]


CELLS = {"Mg2FeH6":(6.312783,1.549673),"MgAlFeH6":(6.151485,1.583367)}


class Benchmark(unittest.TestCase):
    def test_structure(self):
        for name,(a,d) in CELLS.items():
            self.assertEqual((ROOT/f"{name}.in").read_text(),run.pw_input(name,a,d,k=17,save=True))
            elements,cell,pos = run.structure(name,a,d)
            self.assertAlmostEqual(np.linalg.det(cell),a**3/4)
            np.testing.assert_allclose(np.linalg.norm(pos[3:]-pos[0],axis=1),d)
            self.assertEqual(elements.count("H"),6)

    def test_dos_and_bands(self):
        for name in CELLS:
            data = rows("electronic",name)
            self.assertEqual(len(data),4)
            for r in data:
                dt,dh,db = map(float,(r["D_total"],r["D_H"],r["D_bar"]))
                self.assertTrue(0<=dh<=dt)
                self.assertAlmostEqual(dt*dh,db**2)
                if name=="Mg2FeH6":
                    self.assertGreater(float(r["CBM"])-float(r["VBM"]),1.79)
                else:
                    self.assertLess(float(r["band18_min"]),0)
                    self.assertGreater(float(r["band18_max"]),0)
                if r["mesh"]=="17" and float(r["width_eV"])==.1:
                    grid = np.loadtxt(ROOT/f"{name}_dos.csv",delimiter=",",skiprows=1)
                    self.assertEqual(grid.shape,(701,3))
                    np.testing.assert_allclose(grid[400],[0.,dt,dh],rtol=1e-7)
            samples = np.loadtxt(ROOT/f"{name}_bands.csv",delimiter=",",skiprows=1)
            np.testing.assert_allclose(samples[0],samples[-1])
            self.assertEqual(len(samples),19)

    def test_gamma_from_forces(self):
        for name,(a,d) in CELLS.items():
            f = {r["run"]:np.array([float(r[axis+str(i)]) for i in range(1,10)
                                   for axis in "xyz"]) for r in rows("forces_eV_A",name)}
            scf = {r["run"]:float(r["energy_Ry"]) for r in rows("scf",name)}
            e0 = scf[max(k for k in scf if k.startswith("relax"))]
            columns = {}
            for tag,(i,j,x) in run.displacements(name):
                if x<0:
                    continue
                m = tag[:-1]+"m"
                col = 3*i+j
                columns[col] = (f[m]-f[tag])/(2*x)
                curvature = (scf[tag]+scf[m]-2*e0)*run.RY/x**2
                self.assertLess(abs(curvature/columns[col][col]-1),.001)
            k = gamma._reconstruct(list(gamma._operations(name,a,d)),columns)
            masses = [run.POT[s][0] for s in run.structure(name,a,d)[0]]
            calc = gamma._spectrum(k,masses)
            table = [float(r["cm_inverse"]) for r in rows("gamma",name)]
            self.assertEqual(len(table),24)
            np.testing.assert_allclose(calc["optical_cm1"],table,atol=.0001)
            self.assertLess(calc["correction_eV_A2"],.016)

    def test_imaginary_mode_is_retained(self):
        # Three negative optical curvatures in a two-particle spring.
        k = -np.kron([[1,-1],[-1,1]],np.eye(3))
        w = gamma._spectrum(k,[2.,2.])["optical_cm1"]
        np.testing.assert_allclose(w,[-521.47]*3,rtol=1e-5)

    def test_rigid_rotations(self):
        q = librations.rotations()
        np.testing.assert_allclose(q.T @ q, np.eye(3))
        np.testing.assert_allclose(q[:9], 0)
        h = q[9:].reshape(6, 3, 3)
        np.testing.assert_allclose(h.sum(axis=0), 0)
        np.testing.assert_allclose(np.einsum("ia,iab->ib", run.AXES, h), 0)

    def test_libration_and_mass_controls(self):
        for name in CELLS:
            k = librations.force_constants(ROOT, name)
            parent = name == "Mg2FeH6"
            for site in ("Mg", "Al"):
                rigid, groups = librations.analyze(k, run.POT[site][0])
                n, freq, h, weight = np.array(groups).T
                self.assertEqual(n.sum(), 24)
                self.assertAlmostEqual(weight.sum(), 1)
                # Spectral second moment equals the directly projected curvature.
                self.assertAlmostEqual(weight @ (freq**2), rigid**2, places=6)
                self.assertLess(h[0], .02)
                low = (227.434, 222.518) if parent else (162.882, 157.325)
                self.assertAlmostEqual(freq[0], low[site == "Al"], delta=.001)
                expected = [[392.197, 1]] if parent else [
                    [325.304, .952658], [836.144, .047342]]
                np.testing.assert_allclose(np.column_stack([freq, weight])[weight>1.e-8],
                                           expected, rtol=0, atol=.0005)
                if parent == (site == "Mg"):
                    recorded = [float(r["cm_inverse"]) for r in rows("gamma", name)]
                    np.testing.assert_allclose(np.repeat(freq, n.astype(int)), recorded)


if __name__=="__main__":
    unittest.main()
