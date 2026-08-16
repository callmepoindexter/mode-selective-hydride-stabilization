# Mode-Selective Stabilization of Metastable High-Tc Hydrides

**Status:** Open research hypothesis / proposed computational research program  
**Primary document:** [Research proposal v1.1 (PDF)](./MHX_Mode_Selective_Stabilization_Research_Proposal_v1.1.pdf)

## Purpose

This repository hosts an AI-assisted, falsifiable research proposal concerning metastable high-temperature hydride superconductors.

The central question is:

> **Can the nuclear motions responsible for strong electron-phonon pairing be sufficiently separated from the nuclear motions that cause hydrogen diffusion, H-H dimerization, or structural reconstruction, so that the destructive coordinates can be selectively stiffened without destroying the useful pairing?**

This repository does **not** report a discovery, synthesis, or new first-principles result. The calculations described in the proposal have not yet been performed by this project.

## Core idea

The proposal distinguishes two nuclear subspaces:

- **G:** pairing-active phonon modes carrying most of the electron-phonon coupling.
- **B:** escape/reconstruction directions derived independently from actual failure trajectories.

The hypothesis is useful only if G and B are not too strongly overlapping.

The proposed computational test is to identify both subspaces, quantify their overlap, then artificially stiffen only the destructive component outside the pairing-active subspace. A confinement sweep would test whether kinetic retention can improve while most of the original pairing strength survives.

If the stabilization required to block escape also destroys the relevant electron-phonon coupling, the central strategy fails.

## Version 1.1 revision

External feedback on the original proposal identified an important gap in the candidate-selection logic: the proposal moved too quickly from the published MgAlFeH6 result to a speculative formal-d7 interpretation.

Version 1.1 changes the hierarchy:

1. **Reproduce the published benchmark physics first.** Mg2FeH6/MgAlFeH6 and Mg2IrH6 must be reproduced closely enough to establish a trusted numerical baseline. If this fails, new-candidate work stops until the discrepancy is understood.
2. **Use the published electronic-design criterion before the d7 heuristic.** Xu et al. selected MgAlFeH6 by looking for favorable electronic DOS features near a band edge and using carrier doping to move the Fermi level into them.
3. **Treat formal d7 only as a secondary, falsifiable clue.**
4. **Advance MgAlRuH6 only if it passes a cheap electronic pre-screen.**
5. Only after a material has a credible electronic/EPC baseline does the project proceed to the G/B mode-separability test.

## Relationship to Xu et al. (2026)

Xu et al.'s design logic is electronic rather than oxidation-state based. Their proposed inexpensive descriptor is the geometric mean of the total and hydrogen-projected DOS at the Fermi level:

`D_bar = sqrt[D_total(E_F) * D_H(E_F)]`

Their work also emphasizes that high DOS near EF can improve pairing while simultaneously increasing lattice instability.

The present G/B hypothesis is **downstream of that problem, not an alternative to it**:

> Given a hydride with favorable H-weighted electronic structure and strong EPC, are the nuclear directions that carry useful pairing sufficiently distinct from the directions that cause irreversible failure?

## Diagnostic material: MgAlRuH6

Ordered **MgAlRuH6** remains a possible 4d diagnostic candidate, but formal d7 counting alone is no longer sufficient reason to advance it.

Before expensive EPC or kinetic calculations, it should pass a cheap electronic screen:

- metallicity and magnetic state;
- location of EF relative to relevant DOS/van Hove features;
- total DOS and H-projected DOS at EF;
- the Xu et al. average projected DOS descriptor;
- Ru-H character of the near-EF states;
- comparison with continuously electron-doped Mg2RuH6 and with MgAlFeH6.

If those features are unfavorable, MgAlRuH6 should be rejected regardless of its formal d7 count.

## Revised research sequence

1. Reproduce the published Mg2FeH6/MgAlFeH6 and Mg2IrH6 benchmarks.
2. Perform the cheap electronic pre-screen of the Ru analogue.
3. For electronically credible systems, identify the pairing-active phonon subspace G.
4. Independently identify dominant escape directions B using AIMD/PIMD and reaction-path methods.
5. Quantify G/B overlap.
6. Apply the artificial restoring-force test and sweep confinement strength.
7. Build the Pareto frontier between retained pairing/Tc and improved kinetic stability.
8. Only if the artificial test succeeds, investigate whether real chemistry can approximate the required anisotropic force response.

## Explicit non-claims

- No room-temperature superconductor has been discovered.
- No new compound has been synthesized by this project.
- No original DFT, DFPT, Eliashberg, MD, PIMD, or SSCHA results are claimed yet.
- The formal-d7 motif is a secondary screening hypothesis, not an established rule.
- The Xu et al. DOS descriptor is not assumed to guarantee high Tc or kinetic stability.
- The proposed separability threshold is operational, not a universal physical constant.
- Artificial mode-selective confinement is a computational test, not proof that a real chemical scaffold exists.

## What feedback would be most useful?

Technical falsification is the goal. In particular:

1. Is the proposed pairing/escape subspace separation physically meaningful once strong anharmonicity is included?
2. Is there a better mathematical overlap metric?
3. Does the proposed artificial force-constant perturbation cleanly test the intended hypothesis?
4. Is the revised relationship between the Xu et al. DOS criterion and the d7 heuristic scientifically sensible?
5. Is MgAlRuH6 worth screening after the electronic pre-test described above?
6. What is the cheapest calculation that could falsify the central idea?

## AI-use disclosure

ChatGPT was used extensively for literature synthesis, hypothesis exploration and challenge, mathematical formalization, organization, and drafting. The repository owner is not presenting himself as a trained condensed-matter physicist or materials scientist. Every equation, proposed material, interpretation, citation, and computational strategy should be independently checked.

## Current status

**Proposal stage only.** Benchmark reproduction is a hard gate. No novel candidate should be treated as a result until the published baseline is reproduced and the candidate passes the electronic pre-screen.

### Documents

- 📄 **[Research proposal v1.1](./MHX_Mode_Selective_Stabilization_Research_Proposal_v1.1.pdf)**
- 📄 **[Original v1.0 proposal](./MHX_Mode_Selective_Stabilization_Research_Proposal.pdf)**

Constructive criticism, falsification attempts, and technically grounded collaboration are welcome.
