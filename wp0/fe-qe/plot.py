"""Plot the two WP0 band paths and projected densities from the CSVs."""
import argparse
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot(results):
    ink, blue, green, orange = "#193549", "#315fbb", "#006d67", "#ba4900"
    fig = plt.figure(figsize=(12, 5.75))
    gs = fig.add_gridspec(1, 5, width_ratios=[1.7, 1, .34, 1.7, 1],
                          left=.067, right=.978, bottom=.216, top=.792, wspace=.075)
    for j, (name, title) in enumerate([("Mg2FeH6", "Mg₂FeH₆"), ("MgAlFeH6", "MgAlFeH₆")]):
        band = fig.add_subplot(gs[0, 3*j])
        dos = fig.add_subplot(gs[0, 3*j+1], sharey=band)
        samples = np.loadtxt(results/f"{name}_bands.csv", delimiter=",", skiprows=1)
        path, bands = samples[:,:3], samples[:,3:]
        # Use Cartesian distances in the fcc reciprocal basis (units of 2π/a).
        delta = np.diff(path, axis=0) @ (np.ones((3, 3)) - 2*np.eye(3))
        x = np.r_[0, np.linalg.norm(delta, axis=1).cumsum()]
        points = band.plot(x, bands, "o-", color=blue, ms=3.5, lw=1.1)[0]
        band.set_xticks(x[[0, 6, 9, 12, 18]], ["Γ", "X", "W", "L", "Γ"])
        band.set_xlim(x[0], x[-1])
        band.set_ylabel(r"$E - E_{\mathrm{F}}$ (eV)", color=ink)
        band.set_xlabel("Wave vector", color=ink)
        grid,total,hydrogen = np.loadtxt(results/f"{name}_dos.csv", delimiter=",", skiprows=1).T
        dos.fill_betweenx(grid, 0, total, color=green, alpha=.10)
        all_states, = dos.plot(total, grid, color=green, lw=1.6)
        h_states, = dos.plot(hydrogen, grid, color=orange, lw=1.6)
        dos.set_xlim(0, 10)
        dos.set_xticks([0, 5, 10])
        dos.tick_params(axis="y", left=False, labelleft=False)
        dos.set_xlabel("DOS (states/eV/cell)", color=ink)
        for ax in (band, dos):
            ax.set_ylim(-3., 2.3)
            ax.set_axisbelow(True)
            ax.grid(color="#dbe4e9", lw=.65)
            ax.spines[:].set_color("#b6c5cf")
            ax.tick_params(colors=ink, length=3)
            ef = ax.axhline(0, ls="--", color=ink, lw=1.1)
        center = (band.get_position().x0 + dos.get_position().x1)/2
        fig.text(center, .836, title, ha="center", color=ink, weight="bold", size=15)
    fig.legend([points, all_states, h_states, ef],
               ["Band samples (12³)", "Total DOS (17³)", "H 1s DOS (17³)", "Fermi level"],
               loc="upper center", ncol=4, frameon=False, labelcolor=ink, fontsize=11)
    fig.text(.52, .045, "Lines between band samples guide the eye. DOS uses a 0.10 eV Gaussian "
             "width. Each mesh uses its own Fermi level.", ha="center", color=ink, size=10)
    fig.savefig(Path(__file__).with_name("overview.png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?", default=Path("results"))
    plot(parser.parse_args().results)
