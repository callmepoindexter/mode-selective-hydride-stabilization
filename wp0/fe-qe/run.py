"""WP0 symmetry-constrained Fe hydride benchmark, Quantum ESPRESSO 7.6."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import time

import numpy as np

POT = {
    "Fe": (55.845, "Fe.pbesol-spn-kjpaw_psl.1.0.0.UPF",
           "e4d11770025d726f6244b8d5bbc32c3de1de79b1fb3f96ef3b2b1eeec4f117b8"),
    "Mg": (24.305, "Mg.pbesol-spnl-kjpaw_psl.1.0.0.UPF",
           "ecd77be55cbec4cb1ae6af21fb88f65700173a1128a42ad94e74572214e4cd9d"),
    "Al": (26.982, "Al.pbesol-n-kjpaw_psl.1.0.0.UPF",
           "0a36cbca2d703e174aebdaf9c48406631d8289a5f31a19e281dc0d88d42f6abf"),
    "H": (1.008, "H.pbesol-kjpaw_psl.0.1.UPF",
          "661df1285534b12d58f2dc0340361cac2f8e14f67cd4a533da54fa43a30449bb"),
}
START = {"Mg2FeH6": (6.4, 1.56), "MgAlFeH6": (6.24, 1.6224)}
AXES = np.vstack([np.eye(3), -np.eye(3)])
RY = 13.605693123
BOHR = 0.529177210903


def structure(name, a, d):
    elements = ["Fe", "Mg", "Mg" if name == "Mg2FeH6" else "Al"] + ["H"] * 6
    lattice = (np.ones((3, 3)) - np.eye(3)) * (a / 2)
    xyz = np.vstack([np.full(3, a / 2), np.full(3, .75*a), np.full(3, .25*a),
                     np.full(3, a / 2) + d * AXES])
    return elements, lattice, xyz


def pw_input(name, a, d, k=6, cut=75, sigma=.015, spin=False, save=False,
             displacement=None, strict=False):
    elements, lattice, xyz = structure(name, a, d)
    if displacement is not None:
        atom, axis, amount = displacement
        xyz[atom,axis] += amount
    species = list(dict.fromkeys(elements))
    mag = "nspin=2, starting_magnetization(1)=0.35," if spin else "nspin=1,"
    io = "low" if save else "none"
    text = f"""&CONTROL
 calculation='scf', prefix='feh', pseudo_dir='../pp/', outdir='./',
 disk_io='{io}', tprnfor=.true., tstress=.true.
/
&SYSTEM
 ibrav=0, nat=9, ntyp={len(species)}, ecutwfc={cut}, ecutrho={cut*8},
 {mag} occupations='smearing', smearing='mv', degauss={sigma}
/
&ELECTRONS
 conv_thr=1.d-8, mixing_beta=0.35, electron_maxstep=120
/
ATOMIC_SPECIES
"""
    text += "".join(f"{s} {POT[s][0]} {POT[s][1]}\n" for s in species)
    vec = lambda x: " ".join(f"{t:.10f}" for t in x) + "\n"
    text += "CELL_PARAMETERS angstrom\n" + "".join(map(vec, lattice))
    text += "ATOMIC_POSITIONS angstrom\n"
    text += "".join(f"{s} " + vec(v) for s,v in zip(elements,xyz))
    if strict:
        text = text.replace("1.d-8","1.d-10")
    return text + f"K_POINTS automatic\n{k} {k} {k} 0 0 0\n"


def execute(directory, program, text, label):
    directory.mkdir(exist_ok=True, parents=True)
    src, dst = directory/(label+".in"), directory/(label+".out")
    if src.exists() and src.read_text() != text:
        raise ValueError(f"Stale input in {directory}")
    if dst.exists() and not src.exists():
        raise ValueError(f"Cannot verify cached result in {directory}")
    if dst.exists():
        return dst.read_text()
    src.write_text(text)
    tmp = directory/(label+".log")
    cleanup = False
    with tmp.open("w") as stream:
        with subprocess.Popen([program, "-in", src.name], cwd=directory, stdout=stream,
                              stderr=subprocess.STDOUT) as proc:
            deadline = time.monotonic() + 1200
            try:
                while proc.poll() is None:
                    if time.monotonic() > deadline:
                        raise TimeoutError(tmp)
                    if "JOB DONE." in tmp.read_text(errors="replace"):
                        try:
                            proc.wait(timeout=6)
                        except subprocess.TimeoutExpired:
                            cleanup = True
                            (directory/(label+".cleanup")).write_text("Stopped after JOB DONE.\n")
                        break
                    time.sleep(.7)
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        proc.kill()
    out = tmp.read_text()
    if ("JOB DONE." not in out or "Error in routine" in out or "convergence NOT achieved" in out
            or (proc.returncode and not cleanup)):
        raise RuntimeError(tmp)
    tmp.replace(dst)
    return out


def parse(out):
    if "convergence has been achieved" not in out or "JOB DONE." not in out:
        raise ValueError("Incomplete SCF")
    def last(s):
        return float(re.findall(s, out)[-1])
    f = np.array(re.findall(r"force =\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)",out),float)
    if f.shape != (9,3):
        raise ValueError("Missing forces")
    f *= RY / BOHR
    result = dict(energy_Ry=last(r"!\s+total energy\s+=\s+([-\d.]+)"),
                pressure_kbar=last(r"P=\s+([-\d.]+)"),
                radial_eV_A=(f[3:]*AXES).sum()/6,
                max_eV_A=np.linalg.norm(f,axis=1).max(),
                EF_eV=last(r"the Fermi energy is\s+([-\d.]+)"),
                n_k=int(last(r"number of k points=\s+(\d+)")))
    if "total magnetization" in out:
        result["moment_muB"] = last(r"total magnetization\s+=\s+([-\d.]+)")
    if not np.isfinite(list(result.values())).all() or not np.isfinite(f).all():
        raise ValueError("Non-finite SCF output")
    return result


def scf(work, name, tag, a, d, **kw):
    folder = work/(name+"_"+tag)
    out = execute(folder, "pw.x", pw_input(name, a, d, **kw), "scf")
    values = parse(out)
    print(name, tag, a, d, values, flush=True)
    return np.array([values["pressure_kbar"], values["radial_eV_A"]])


def optimize(work, pool):
    # P and outward Fe-H force vanish at a cubic stationary point.
    # Separate changes of the conventional cell edge and bond length.
    steps = np.array([[0.,0.],[.03,0.],[0.,.02]])
    calls = [(work,n,f"seed{i}",*np.round(x+step,6))
             for n,x in START.items() for i,step in enumerate(steps)]
    jobs = [pool.submit(scf,*a) for a in calls]
    results = {}
    def solve(n, v):
        x = np.array(START[n])
        y = v[0]
        jac = np.column_stack(((v[1]-y)/.03,(v[2]-y)/.02))
        for i in range(1,9):
            dx = np.linalg.solve(jac,-y)
            x1 = np.round(x + np.clip(dx,[-.12,-.065],[.12,.065]),6)
            y1 = scf(work,n,f"relax{i}",*x1)
            if abs(y1[0]) < .25 and abs(y1[1]) < .0007:
                return x1
            h = x1-x
            jac += np.outer(y1-y-jac@h,h)/(h@h)
            x,y = x1,y1
        raise RuntimeError(f"Relaxation failed for {n}")
    solution = [pool.submit(solve,n,[j.result() for j in jobs[3*i:3*i+3]])
                for i,n in enumerate(START)]
    for n,j in zip(START,solution):
        results[n] = j.result()
    return results


def projected(work, name, tag, cell, k):
    scf(work,name,tag,*cell,k=k,save=True)
    folder = work/(name+"_"+tag)
    ef = parse((folder/"scf.out").read_text())["EF_eV"]
    # projwfc writes energy in eV, broadening in Ry.
    text = f"""&PROJWFC
 prefix='feh', outdir='./', filpdos='w100', ngauss=0,
 degauss={.1/RY:.12f}, Emin={ef-4:.6f}, Emax={ef+3:.6f}, DeltaE=0.01
/
"""
    execute(folder,"projwfc.x",text,"w100")


def displacements(name):
    pairs = [(3,1),(3,0),(0,0),(1,0)]
    if name == "MgAlFeH6":
        pairs.append((2,0))
    for i,j in pairs:
        for sign,x in [("p",.015),("m",-.015)]:
            yield f"ph{i}{j}{sign}", (i,j,x)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("task", choices=["relax","checks","dense","gamma","spin","all"])
    p.add_argument("--work", type=Path, default=Path("scratch"))
    p.add_argument("--jobs", type=int, default=2)
    args = p.parse_args()
    for _,fn,h in POT.values():
        if sha256((args.work/"pp"/fn).read_bytes()).hexdigest() != h:
            raise ValueError(fn)
    with ThreadPoolExecutor(args.jobs) as pool:
        cells = optimize(args.work, pool)
        print(cells)
        jobs = []
        for n,x in cells.items():
            if args.task in ("gamma","all"):
                for tag,vec in displacements(n):
                    jobs.append(pool.submit(scf,args.work,n,tag,*x,displacement=vec))
            if args.task in ("spin","all") and n == "MgAlFeH6":
                for mag in (True,False):
                    tag = "spin8" if mag else "ref8"
                    jobs.append(pool.submit(scf,args.work,n,tag,*x,k=8,spin=mag,strict=True))
            if args.task in ("checks","all"):
                for tag,kw in [("spin",dict(spin=True)), ("cut60",dict(cut=60)),
                               ("narrow",dict(k=8,sigma=.008)), ("k8",dict(k=8))]:
                    jobs.append(pool.submit(scf,args.work,n,tag,*x,**kw))
            if args.task in ("dense","all"):
                for k in (17,12):
                    jobs.append(pool.submit(projected,args.work,n,f"k{k}",x,k))
        for j in jobs:
            j.result()


if __name__ == "__main__":
    main()
