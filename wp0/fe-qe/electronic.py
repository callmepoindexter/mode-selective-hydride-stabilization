"""Extract scalar-relativistic bands and verify H weights from both QE XML files."""
import re
from xml.etree import ElementTree as ET

import numpy as np

from run import RY, parse


def array(node):
    return np.fromstring(node.text, sep=" ")


def projected(folder):
    # pw.x schema is in Hartree, atomic_proj.xml in Ry.
    output = ET.parse(folder/"feh.save/data-file-schema.xml").find("output")
    bands = output.find("band_structure")
    proj = ET.parse(folder/"feh.save/atomic_proj.xml")
    h = proj.find("HEADER").attrib
    es = proj.find("EIGENSTATES")
    n,nb = int(h["NUMBER_OF_K-POINTS"]),int(h["NUMBER_OF_BANDS"])
    nproj = int(h["NUMBER_OF_ATOMIC_WFC"])
    ef = 2*RY*float(bands.findtext("fermi_energy"))
    info = parse((folder/"scf.out").read_text())
    if (n != info["n_k"] or abs(info["EF_eV"]-ef)>.0001
            or abs(ef-float(h["FERMI_ENERGY"])*RY)>1e-7
            or int(h["NUMBER_OF_SPIN_COMPONENTS"])!=1):
        raise ValueError("SCF/projection dimensions or reference energy differ")
    local = folder/"w100.out"
    log = (local if local.exists() else folder/"w100.log").read_text()
    if "JOB DONE." not in log or "Error in routine" in log:
        raise ValueError("Incomplete projwfc output")
    hid = [int(i)-1 for i in re.findall(r"state #\s*(\d+): atom\s+\d+ \(H\s*\)",log)]
    if len(set(hid))!=6 or len(hid)!=6:
        raise ValueError("Expected the six H 1s functions")
    ks = bands.findall("ks_energies")
    kpts = np.array([array(x.find("k_point")) for x in ks])
    weights = np.array([float(x.find("k_point").attrib["weight"]) for x in ks])
    ev = 2*RY*np.array([array(x.find("eigenvalues")) for x in ks])
    if ev.shape!=(n,nb) or not np.isclose(weights.sum(),2.):
        raise ValueError("Expected nonmagnetic k weights including spin")
    np.testing.assert_allclose(ev,RY*np.array([array(x) for x in es.findall("E")]),atol=1.e-7)
    np.testing.assert_allclose(kpts,[array(x) for x in es.findall("K-POINT")],atol=1.e-8)
    np.testing.assert_allclose(weights,[float(x.attrib["Weight"]) for x in es.findall("K-POINT")])
    amplitudes = []
    for p in es.findall("PROJS"):
        states = p.findall("ATOMIC_WFC")
        if [int(x.attrib["index"]) for x in states] != list(range(1,nproj+1)):
            raise ValueError("Missing or reordered atom projectors")
        z = np.array([array(x) for x in states]).reshape(nproj,nb,2)
        amplitudes.append((z[hid]**2).sum(axis=(0,2)))
    hydrogen = np.array(amplitudes)
    if (hydrogen.shape != ev.shape or not np.isfinite(hydrogen).all()
            or hydrogen.max()>1.000001):
        raise ValueError("Invalid H weights")
    reciprocal = np.array([array(x) for x in output.find("basis_set/reciprocal_lattice")])
    return kpts@np.linalg.inv(reciprocal),weights,ev-ef,hydrogen,ef


def density(grid, weights, energies, hydrogen, width):
    # Same Gaussian convention as QE ngauss=0. Width in eV.
    result = []
    for x in grid:
        g = weights[:,None]*np.exp(-((energies-x)/width)**2)/(np.sqrt(np.pi)*width)
        result.append([g.sum(),(g*hydrogen).sum()])
    return np.array(result)


def crosscheck(folder, weights, energies, hydrogen, ef):
    """Compare independent XML reconstruction with QE printed columns at 0.1 eV."""
    all_dos = np.loadtxt(folder/"w100.pdos_tot")
    sites = sorted(folder.glob("w100.pdos_atm#*(H)*"))
    if len(sites)!=6 or len(all_dos)<700:
        raise ValueError("Missing DOS channels")
    ref = np.column_stack((all_dos[:,1], sum(np.loadtxt(f)[:,1] for f in sites)))
    # Printed energies have only three decimal places. The requested grid
    # starts at EF (rounded to four decimals) minus 4 eV.
    grid = round(ef,4)-4+.01*np.arange(len(all_dos))
    np.testing.assert_allclose(grid, all_dos[:,0], atol=.00051)
    rebuilt = density(grid-ef, weights, energies, hydrogen, .10)
    err = abs(ref-rebuilt).max(axis=0)
    return err


def path12(frac, energies):
    """Γ–X–W–L–Γ nodes on the 12³ mesh, without interpolation.

    The undistorted cubic cells, including Td with time reversal, admit
    all signed Cartesian permutations for their nonmagnetic eigenvalues.
    """
    from itertools import permutations, product
    reciprocal = np.ones((3,3))-2*np.eye(3)
    lookup = {}
    for p in permutations(range(3)):
        for signs in product([-1,1], repeat=3):
            f = ((frac@reciprocal)[:,p]*signs)@np.linalg.inv(reciprocal)
            np.testing.assert_allclose(12*f,np.rint(12*f),atol=1e-6)
            for i,v in enumerate(np.rint(12*f).astype(int)%12):
                key = tuple(v)
                if key in lookup and lookup[key]!=i:
                    raise ValueError("Duplicate inequivalent point")
                lookup[key] = i
    if len(lookup)!=12**3:
        raise ValueError("Incomplete stars")
    vertices = np.array([[0,0,0],[6,0,6],[6,3,9],[6,6,6],[0,0,0]])
    path = [vertices[0]]
    for a,b in zip(vertices,vertices[1:]):
        count = np.gcd.reduce(abs(b-a))
        path.extend(a + i*(b-a)//count for i in range(1,count+1))
    bands = np.array([energies[lookup[tuple(v)]] for v in path])
    return np.array(path)/12,bands
