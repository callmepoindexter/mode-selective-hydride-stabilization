# Mode-Selective Stabilization of Metastable High-Tc Hydrides

**Status:** Open research hypothesis / proposed computational research program  
**Primary document:** [Research Proposal v1.1 (PDF)](./MHX_Mode_Selective_Stabilization_Research_Proposal_v1.1.pdf)

> **This repository does not report a superconducting discovery or new first-principles result.**
> It presents a falsifiable research hypothesis and a staged computational program designed to determine whether the idea survives contact with actual physics.

---

## Current Collaboration Request

The project is currently looking for a **small, concrete first computational contribution**, not execution of the entire research program.

### Highest priority: WP0 benchmark reproduction

The immediate need is an independent reproduction of the published **Mg2FeH6 / MgAlFeH6** computational baseline.

The most useful initial package would include:

- relaxed Mg2FeH6 and ordered MgAlFeH6 structures;
- lattice parameters and symmetry;
- magnetic-state checks where relevant;
- electronic band structures;
- total electronic DOS;
- hydrogen-projected DOS near the Fermi level;
- location of the Fermi level relative to important band-edge / DOS features;
- the Xu et al. electronic descriptor, where reproducible from the published methodology;
- basic harmonic phonon stability;
- calculation settings and convergence notes.

**WP0 is a hard gate.**

If the published benchmark physics cannot be reproduced and the discrepancy cannot be understood, new-candidate work should pause rather than build additional claims on an untrusted numerical foundation.

➡️ **[WP0: Reproduce Mg2FeH6 / MgAlFeH6 benchmark](./issues/1)**

### Next only if WP0 succeeds: cheap Ru pre-screen

If WP0 succeeds, the next task is deliberately much cheaper than a full superconductivity calculation.

The question is simply whether **Mg2RuH6 / MgAlRuH6** actually reproduces the favorable H-rich near-Fermi-level electronic ingredients that motivate MgAlFeH6.

This stage would examine:

- relaxed structure;
- metallic versus insulating behavior;
- magnetic state;
- band structure;
- total DOS near EF;
- H-projected DOS near EF;
- Ru-H orbital character near EF;
- position of EF relative to strong DOS / van Hove features;
- comparison with Mg2FeH6 / MgAlFeH6;
- continuous electron doping of Mg2RuH6 before relying on substitution chemistry.

If that electronic pre-screen is unfavorable, **MgAlRuH6 should be rejected**, regardless of its formal electron count.

➡️ **[WP1: Cheap electronic pre-screen of Mg2RuH6 / MgAlRuH6](./issues/2)**

### What I am *not* asking collaborators to do yet

No one is currently being asked to take on the entire proposal.

The present collaboration request does **not** require:

- full EPC calculations for a new compound;
- anisotropic Eliashberg calculations;
- SSCHA;
- AIMD/PIMD;
- NEB or metadynamics;
- large-scale high-throughput screening;
- implementation of the custom G/B projector experiment;
- synthesis.

Those stages become relevant only if the earlier gates justify them.

### How to contribute

Qualified contributors are welcome to:

- comment directly on the relevant GitHub issue with results or methodological criticism;
- open a pull request containing input files, structures, scripts, convergence notes, plots, or analysis;
- link an external research-data archive when raw outputs are too large for GitHub;
- suggest a cheaper or more decisive falsification test.

**Negative results are useful.**

A calculation that rejects a candidate or exposes a flaw in the proposed workflow is a successful scientific contribution.

---

## Purpose

This repository hosts an AI-assisted, falsifiable research proposal concerning metastable high-temperature hydride superconductors.

The central question is:

> **Can the nuclear motions responsible for strong electron-phonon pairing be sufficiently separated from the nuclear motions that cause hydrogen diffusion, H-H dimerization, or structural reconstruction, so that the destructive coordinates can be selectively stiffened without destroying the useful pairing?**

The calculations described in this project have **not yet been performed by this project**.

The immediate goal is therefore not to announce a material or Tc.

It is to determine whether the proposed mechanism is physically meaningful and worth testing.

---

## Core Idea

The proposal distinguishes two nuclear subspaces:

- **G:** pairing-active phonon modes carrying most of the electron-phonon coupling.
- **B:** escape/reconstruction directions derived independently from actual failure trajectories.

The hypothesis becomes interesting only if **G and B are not too strongly overlapping**.

The proposed computational experiment is to:

1. identify the pairing-active phonon subspace;
2. independently identify destructive escape/reconstruction coordinates;
3. quantify their overlap;
4. artificially stiffen only the destructive component outside the pairing-active subspace;
5. sweep the confinement strength;
6. recalculate both superconducting and kinetic properties.

The decisive output would be a **Pareto frontier between retained pairing/Tc and improved kinetic stability**.

If enough stabilization to suppress hydrogen escape also destroys the relevant electron-phonon coupling, the central strategy fails.

If kinetic retention can improve substantially while most useful pairing survives, the resulting anisotropic force-constant pattern becomes a potential inverse-design target for real chemistry.

---

## Version 1.1 Revision

The original proposal moved too quickly from the published MgAlFeH6 result to a speculative **formal-d7** interpretation.

External technical feedback correctly identified that the published candidate-selection logic needed to be treated more carefully.

Version 1.1 therefore changes the hierarchy:

1. **Reproduce the published benchmark physics first.**
2. **Use the published electronic-design criterion before the d7 heuristic.**
3. **Treat formal d7 only as a secondary, falsifiable clue.**
4. **Advance MgAlRuH6 only if it passes a cheap electronic pre-screen.**
5. Only after a system has a credible electronic/EPC baseline does the project proceed to the G/B mode-separability test.

This revision is intended to make the project easier to falsify and less dependent on speculative candidate selection.

---

## Relationship to Xu et al. (2026)

Xu et al.'s design logic for MgAlFeH6 is fundamentally **electronic**, not based on formal oxidation-state bookkeeping.

Their approach considers favorable electronic DOS features near a band edge and uses carrier modification to move the Fermi level into those states.

A low-cost descriptor introduced in that work combines total and hydrogen-projected DOS at the Fermi level:

```text
D_bar = sqrt[D_total(E_F) * D_H(E_F)]
