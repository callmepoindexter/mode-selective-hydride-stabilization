# WP0 · Iron hydrides with Quantum ESPRESSO

**Partial independent reproduction for [issue #1](https://github.com/callmepoindexter/mode-selective-hydride-stabilization/issues/1).** The calculations reproduce the change from a gapped parent to a metal with hydrogen weight near the Fermi level. The calculated MgAlFeH₆ cell edge is about 1.4% smaller than the published value. Keep WP0 open for further convergence work and phonons beyond Γ. No transition temperature or electron–phonon coupling was computed.

![Sampled band energies and density of states of the parent and the ordered Al compound](overview.png)

## Comparison with Xu et al.

[Xu et al., Fig. 1 and Methods](https://doi.org/10.1038/s41524-026-02040-x) describe a gap near 2 eV in Mg₂FeH₆, a metallic ordered Al derivative with hydrogen character near the Fermi level and an Al compound lattice constant around 6.24 Å. The numbers below are from this run. One primitive cell contains one formula unit.

| Quantity | Mg₂FeH₆ | Ordered MgAlFeH₆ |
|---|---:|---:|
| Space group, imposed and checked | 225 | 216 |
| Conventional cubic edge (Å) | 6.312783 | 6.151485 |
| Fe–H distance (Å) | 1.549673 | 1.583367 |
| Pressure at relaxation mesh (kbar) | −0.02 | +0.01 |
| Largest atomic force at relaxation mesh (eV/Å) | 0.000114 | 0.000200 |
| Largest atomic force at 17³ (eV/Å) | 0.000084 | 0.001624 |
| Sampled gap or band crossing at 17³ | 1.807 eV | Band 18 crosses E_F |
| Γ optical range (cm⁻¹) | 227–1,929 | 157–1,801 |

The ordered cell has a near-Fermi peak. With a 17³ mesh and 0.10 eV Gaussian width, the total DOS maximum in the ±0.5 eV window is 35 meV below E_F, sampled in 5 meV steps. Its exact position varies with resolution. Band 18 spans −0.548 to +2.015 eV relative to E_F on that mesh.

### How stable is the electronic descriptor?

The [table](results/electronic.csv) uses D̄ = √(D_total D_H) at E_F, in states per eV per formula including both spins. D_H sums six Löwdin H 1s projections. This is an estimate for ordered substitution. It need not equal a descriptor from a different projection basis or a continuously charged parent cell. The parent's DOS at E_F is negligible for both widths.

| MgAlFeH₆ mesh | Gaussian width (eV) | Total | H 1s | D̄ |
|---|---:|---:|---:|---:|
| 12³ | 0.10 | 3.927 | 0.837 | 1.813 |
| 17³ | 0.10 | 3.823 | 0.810 | 1.760 |
| 12³ | 0.05 | 4.494 | 0.953 | 2.069 |
| 17³ | 0.05 | 3.901 | 0.822 | 1.791 |

Narrowing the width makes the mesh dependence more pronounced. Avoid using the 12³ narrow-width peak to rank candidates. The band plot uses 19 actual 12³ mesh samples along Γ–X–W–L–Γ, recovered from cubic symmetry and time reversal. The connecting lines illustrate the samples. Each energy zero comes from its own run.

### What softens at Γ?

[Rebuilding both force matrices](librations.py) lets us vary only the mass at site 3 (24.305 or 26.982 u). The other sites, geometry and force constants stay fixed within each row. Frequencies are in cm⁻¹. Bold marks the physical mass choice.

| Force constants | Lowest optical triplet, Mg mass | Lowest optical triplet, Al mass | Rigid FeH₆ libration | Triplets carrying libration weight |
|---|---:|---:|---:|---|
| Mg₂FeH₆ | **227.43** | 222.52 | 392.20 | 392.20 (100%) |
| MgAlFeH₆ | 162.88 | **157.33** | 365.94 | 325.30 (95.27%), 836.14 (4.73%) |

Hydrogen carries just 1.63% and 1.43% of the kinetic weight in the two physical lowest triplets. Changing the cation mass alone shifts these frequencies by about 5 cm⁻¹, far short of the 70 cm⁻¹ difference between materials. The force matrices also differ because chemistry and relaxed geometry change together.

The FeH₆ octahedron can rock about three axes. For each axis **e**, the normalized rigid rotation has displacement **e** × **r̂** / 2 on each H at bond direction **r̂** and zero elsewhere. Collect these three columns in Q. For each group of degenerate mass-weighted eigenvectors V, the share of the rotation subspace is ‖QᵀV‖²_F / 3. Summing within a group avoids dependence on the choice of eigenvectors. The rigid frequency comes from projecting the dynamical matrix onto Q. Its square equals the weighted mean of squared mode frequencies.

The ordered cell has a softer rigid rotation and mixes that motion across two triplets. Both shares and frequencies persist under the mass swap. This harmonic Γ test identifies neither pairing strength nor a hydrogen escape path. [Hagemann and Moyer, Table 4](https://www.unige.ch/sciences/chifi/publis/refs_pdf/ref00054.pdf#page=4) list a parent libration at 460 cm⁻¹ from [Parker et al.](https://doi.org/10.1021/ic970355s). Our 392 cm⁻¹ falls below it. A neutron spectrum can sample wave vectors beyond Γ, so comparing that assignment requires phonon dispersion.

### Which hydrogen motion mixes with the rotation?

[The inversion control](inversion.py) assigns both cations the Mg mass. Inversion I through Fe reverses polar displacements, exchanges the cation sites and swaps opposite H sites. Comparing the optical matrix D with (D + I D Iᵀ)/2 removes only couplings between motions of opposite parity. The parent spectrum is unchanged. In ordered MgAlFeH₆ the lowest optical triplet moves from 162.88 to 199.64 cm⁻¹.

The partner of the rotation about x is a bend in which both ±y hydrogens move along +x and both ±z hydrogens move along −x. The rotation and bend have opposite inversion parity. The code checks that the pair and its cyclic copies form three equivalent closed blocks. In the ordered cell the coupling magnitude is 126,002 cm⁻². Removing it takes the pair from 325.30 and 836.14 to 365.94 and 819.18 cm⁻¹.

Stiffening just this bend while holding the other force constants fixed cannot restore the parent rotation frequency of 392.20 cm⁻¹. The lower eigenvalue of the two-mode block is bounded above by the unchanged rotational diagonal, corresponding to 365.94 cm⁻¹. This is a harmonic matrix control. It leaves the effects of disorder, pairing and hydrogen diffusion open.

## Methods and open checks

* **Structure.** The parent starts at a = 6.40 Å and d = 1.56 Å. For the ordered cell we used the paper's rounded Wyckoff positions with Fe at 4b, Mg at 4d, Al at 4c and H at 24f. The initial Fe–H distance is (0.50 − 0.24) × 6.24 Å. [run.py](run.py) varies the cubic edge and octahedral bond length independently to zero pressure and radial force at 6³. The stopping thresholds are 0.25 kbar and 0.0007 eV/Å. Symmetry was constrained. A lower symmetry minimum remains possible.
* **Settings.** Quantum ESPRESSO 7.6, scalar-relativistic PBEsol PAWs, 75/600 Ry cutoffs, unshifted grids, cold smearing 0.015 Ry, electronic tolerance 10⁻⁸ Ry. The paper used 60 Ry and a 17³ relaxation mesh. The selected Fe file suggests at least 71/496 Ry. At fixed geometry the 60/480 Ry control raises the pressure to 6.46 and 5.98 kbar. The [SCF table](results/scf.csv) includes 8³ controls at 0.015 and 0.008 Ry (k8 and narrow). The 17³ single points give −0.09 and +0.35 kbar. Re-relaxing on the dense grid and comparing PAWs would help investigate the cell mismatch. The dense-grid Al force exceeds the paper's 0.001 eV/Å threshold.
* **Spin.** Starting with Fe polarization 0.35, collinear 6³ runs end at 0.00 and 0.08 μB per cell. A tighter 8³ Al comparison at 10⁻¹⁰ Ry gives 0.00 μB to printed precision and a spin-polarized energy only 0.17 meV per cell higher. No lower-energy ferromagnetic solution was found in these trials. Antiferromagnetic supercells and spin–orbit coupling remain untested.
* **Vibrations.** [gamma.py](gamma.py) uses [central force differences](results/forces_eV_A.csv) with ±0.015 Å displacements along inequivalent Cartesian directions. It fills the 27 × 27 Γ matrix by space-group symmetry, symmetrizes it, projects out translations and mass weights. The largest change per element during correction is 0.0054 and 0.0155 eV/Å² respectively. Unaveraged diagonal terms agree with energy differences within 0.077%. All [24 optical modes per cell](results/gamma.csv) are positive. This tests Γ only, without LO–TO splitting, displacement-size convergence or anharmonic corrections.
* **Execution caveat.** All 45 SCF jobs converged and reported completion. The local macOS Fortran runtime printed floating-point status flags after completion. Some early parent iterations warned about integrated charge. The local MPICH build also had shutdown problems after `projwfc.x` wrote its files and printed `JOB DONE.` The 12³ projection workers were stopped after a grace period and both 17³ projections returned errors in MPI finalization. [electronic.py](electronic.py) checks the complete XML files, k weights, eigenvalues and Fermi energies against the SCF data. Reconstructing the 0.10 eV DOS from eigenvalues and complex projection amplitudes agrees with printed total and summed H results to 0.005 and 0.003 states/eV across the output grids. The 0.05 eV results use the same amplitudes. Replication on another build would be useful.

## Reuse

From this directory, with Python 3.12, NumPy, spglib and Matplotlib, the following commands check the distributed tables and regenerate the figure offline. They launch no simulation workers.

~~~sh
python -B -m unittest discover -v
python -B librations.py
python -B inversion.py
python -B plot.py
~~~

The two [parent](results/Mg2FeH6.in) and [ordered](results/MgAlFeH6.in) input files contain the final geometries and 17³ settings. For a full rerun put `pw.x` and `projwfc.x` on PATH. A serial QE build is sufficient. Use a new scratch directory for each changed configuration. Commands below run on one host. The driver checks the four pseudopotential SHA-256 hashes, caches completed jobs and uses one QE process per job.

~~~sh
mkdir -p scratch/pp
for f in Fe.pbesol-spn-kjpaw_psl.1.0.0.UPF Mg.pbesol-spnl-kjpaw_psl.1.0.0.UPF Al.pbesol-n-kjpaw_psl.1.0.0.UPF H.pbesol-kjpaw_psl.0.1.UPF
do
  curl -fL "https://pseudopotentials.quantum-espresso.org/upf_files/$f" -o "scratch/pp/$f" || exit 1
done
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python -B run.py all --jobs 2
python -B report.py scratch --dest scratch/rebuilt
python -B librations.py scratch/rebuilt
python -B plot.py scratch/rebuilt
~~~

The original run used NumPy 2.5.5, spglib 2.8.0 and Matplotlib 3.11.2. [Quantum ESPRESSO](https://www.quantum-espresso.org/quote/) and [PSlibrary](https://doi.org/10.1016/j.commatsci.2014.07.043) supplied the software and pseudopotentials. The calculations, analysis code and text were produced with OpenAI Codex on local hardware on 12 December 2026. Scientific review and independent replication are welcome.
