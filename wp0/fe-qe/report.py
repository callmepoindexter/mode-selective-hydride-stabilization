"""Build the compact WP0 tables from the QE calculations, without launching QE."""
import argparse
import csv
from pathlib import Path
import re

import numpy as np

from electronic import crosscheck, density, path12, projected
from gamma import gamma
from run import START, RY, BOHR, parse, pw_input, displacements


def table(path, rows):
    with path.open("w", newline="") as stream:
        keys = dict.fromkeys(k for r in rows for k in r)
        writer = csv.DictWriter(stream, fieldnames=keys, lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow({k: format(v,".13g") if isinstance(v,float) else v
                             for k,v in r.items()})


def extract(work, dest):
    dest.mkdir(exist_ok=True, parents=True)
    runs, modes, el, forces = [], [], [], []
    for name in START:
        for src in sorted(work.glob(name+"_*/scf.in")):
            tag = src.parent.name.split("_")[1]
            info = parse(src.with_suffix(".out").read_text())
            runs.append(dict(compound=name, run=tag, **info))
        folder = work/f"{name}_k17"
        text = (folder/"scf.in").read_text()
        pos = text.split("ATOMIC_POSITIONS angstrom\n")[1].splitlines()
        a = round(2*float(pos[0].split()[1]),7)
        d = round(float(pos[3].split()[1])-a/2,7)
        if text != pw_input(name,a,d,k=17,save=True):
            raise ValueError("Unexpected input or geometry")
        (dest/f"{name}.in").write_text(text)
        ref = [f for f in work.glob(name+"_relax*/scf.in")
               if f.read_text()==pw_input(name,a,d)]
        if len(ref)!=1:
            raise ValueError("Missing relaxed reference")
        e0 = parse(ref[0].with_suffix(".out").read_text())["energy_Ry"]
        g = gamma(work,name,a,d)
        freqs = g.pop("optical_cm1")
        for i,v in enumerate(freqs):
            modes.append(dict(compound=name,mode=i+1,cm_inverse=v))
        # Force components and energy differences are independent curvatures.
        entries = {}
        for tag,(i,j,x) in displacements(name):
            log = (work/f"{name}_{tag}/scf.out").read_text()
            f = np.array(re.findall(r"force =\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)",log),float)
            entries[i,j,x] = parse(log)["energy_Ry"], f[i,j]*RY/BOHR
            forces.append(dict(compound=name,run=tag,**{
                f"{axis}{k}":v for k,vec in enumerate(f*RY/BOHR,1) for axis,v in zip("xyz",vec)}))
        errors = []
        for i,j,x in entries:
            if x>0:
                ep,fp = entries[i,j,x]
                em,fm = entries[i,j,-x]
                force = (fm-fp)/(2*x)
                errors.append(abs(1-(ep+em-2*e0)*RY/(x*x*force)))
        print(name, a, d, g, "max curvature discrepancy", max(errors))
        if max(errors)>.002:
            raise ValueError("Check energy and force derivatives")
        for mesh in (12,17):
            root = work/f"{name}_k{mesh}"
            if (root/"scf.in").read_text()!=pw_input(name,a,d,k=mesh,save=True):
                raise ValueError("Mesh geometry mismatch")
            frac,w,e,h,ef = projected(root)
            err = crosscheck(root,w,e,h,ef)
            if not (err[0]<.0051 and err[1]<.0031):
                raise ValueError(f"Printed DOS inconsistency {err}")
            if mesh==12:
                points,bands = path12(frac,e)
                header = "k1,k2,k3," + ",".join(f"E{i+1}" for i in range(bands.shape[1]))
                np.savetxt(dest/f"{name}_bands.csv",np.column_stack((points,bands)),
                           fmt="%.7f",delimiter=",",header=header,comments="")
            else:
                grid = np.linspace(-4,3,701)
                spectrum = density(grid,w,e,h,.1)
                np.savetxt(dest/f"{name}_dos.csv",np.column_stack((grid,spectrum)),
                           fmt="%.8g",delimiter=",",header="E_minus_EF_eV,total,H_1s",comments="")
            # 42 valence electrons fill 21 bands. For the 35-electron alloy
            # inspect the band that crosses EF instead of assigning a gap.
            parent = name=="Mg2FeH6"
            edge = (dict(VBM=e[:,20].max(),CBM=e[:,21].min()) if parent else
                    dict(band18_min=e[:,17].min(),band18_max=e[:,17].max()))
            grid = np.linspace(-.5,.5,201)
            for width in (.10,.05):
                dos = density(grid,w,e,h,width)
                total,H = dos[100]
                peak = grid[np.argmax(dos[:,0])] if not parent else None
                el.append(dict(compound=name,mesh=mesh,width_eV=width,EF_eV=ef,
                               D_total=total,D_H=H,D_bar=np.sqrt(total*H),
                               local_max_eV=peak,**edge))
            print(name,mesh,"max total, H DOS discrepancies",err)
    table(dest/"scf.csv",runs)
    table(dest/"electronic.csv",el)
    table(dest/"gamma.csv",modes)
    table(dest/"forces_eV_A.csv",forces)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work",type=Path)
    parser.add_argument("--dest",type=Path,default=Path("results"))
    args = parser.parse_args()
    extract(args.work,args.dest)
