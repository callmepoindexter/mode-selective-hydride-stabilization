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

➡️ **[WP0: Reproduce Mg2FeH6 / MgAlFeH6 benchmark](https://github.com/callmepoindexter/mode-selective-hydride-stabilization/issues/1)**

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

➡️ **[WP1: Cheap electronic pre-screen of Mg2RuH6 / MgAlRuH6](https://github.com/callmepoindexter/mode-selective-hydride-stabilization/issues/2)**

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

`D_bar = sqrt[D_total(E_F) * D_H(E_F)]`

The physical motivation is straightforward:

- large DOS near EF can favor strong electron-phonon coupling;
- substantial hydrogen character allows high-frequency H vibrations to participate strongly;
- pushing DOS too high can also bring the lattice closer to instability.

That tension is directly relevant to this proposal.

The present G/B hypothesis is **downstream of the Xu et al. electronic-design problem, not an alternative to it**:

> Given a hydride with favorable H-weighted electronic structure and strong EPC, are the nuclear directions responsible for useful pairing sufficiently distinct from the directions responsible for irreversible structural failure?

---

## Diagnostic Candidate: MgAlRuH6

Ordered **MgAlRuH6** remains a possible diagnostic 4d candidate.

However, formal d7 counting alone is **not** considered sufficient reason to perform expensive calculations on it.

Before EPC, PIMD, or other high-cost work, it should pass a cheap electronic pre-screen examining:

- metallicity;
- magnetic state;
- total DOS near EF;
- H-projected DOS near EF;
- Ru-H orbital character near EF;
- position of EF relative to relevant DOS / van Hove features;
- the Xu-style DOS descriptor;
- continuous electron doping of Mg2RuH6;
- comparison with Mg2FeH6 / MgAlFeH6.

If those features are unfavorable, **MgAlRuH6 should be discarded**.

That outcome would not invalidate the central mode-separability hypothesis.

---

## Secondary Hypothesis: Formal d7 MH6 Motif

A recurring formal-electron-count pattern was noticed among several interesting MH6-type systems.

For an idealized low-spin octahedral d7 description:

`t2g^6 eg*^1`

This suggests a possible secondary heuristic involving partial occupation of a metal-H antibonding manifold near EF.

However:

- formal oxidation states are bookkeeping devices;
- literal integer charge localization is not assumed;
- the pattern is not treated as a universal superconductivity rule;
- the d7 hypothesis should be abandoned if broader calculations fail to support it.

The mode-separability hypothesis does **not** depend on d7 being correct.

---

## Revised Research Sequence

### Stage 0: Benchmark reproduction

Reproduce key results for:

- Mg2FeH6;
- MgAlFeH6;
- Mg2IrH6.

Relevant quantities include:

- relaxed structures;
- electronic DOS;
- H-projected DOS;
- band structure;
- phonons;
- magnetic state;
- key EPC quantities where practical;
- convergence behavior.

**No new-candidate claim should advance if this stage fails.**

### Stage 1: Cheap electronic screening

Evaluate Mg2RuH6 and, only if justified, MgAlRuH6.

The purpose is not to calculate Tc immediately.

The purpose is to answer:

> Does the Ru system actually reproduce the favorable H-rich electronic structure that made MgAlFeH6 interesting?

### Stage 2: Mode-resolved superconductivity

For electronically credible systems:

- calculate α²F(ω);
- total and mode-resolved λ;
- ωlog;
- isotropic and/or anisotropic Eliashberg Tc where justified.

Define the pairing-active subspace **G** using several λ thresholds, for example 70%, 80%, and 90%.

### Stage 3: Quantum and kinetic stability

Use appropriate combinations of:

- AIMD;
- PIMD;
- SSCHA or related anharmonic methods;
- NEB;
- metadynamics;
- transition-path analysis.

Identify dominant destructive coordinates such as:

- H diffusion;
- H-H dimerization;
- vacancy motion;
- structural reconstruction;
- octahedral collapse.

These trajectories define the escape/reconstruction subspace **B**.

### Stage 4: Test mode separability

Construct the overlap between G and B.

A simple starting descriptor proposed in the technical document is:

`S_sep = 1 - (1/N_B) Σ_j <q_j|P_G|q_j>`

The scalar score itself is not assumed to be fundamental.

The complete overlap spectrum, sensitivity to anharmonicity, basis choice, and curved reaction paths are more important.

### Stage 5: Artificial anisotropic confinement

Apply an artificial force-constant correction of the form:

`ΔK(κ) = κ (I - P_G) P_B (I - P_G)`

Then sweep κ and recalculate:

- phonons;
- α²F;
- λ;
- Tc;
- diffusion;
- escape barriers;
- H-H formation;
- structural retention.

The central result is the tradeoff between **retained pairing** and **suppressed failure**.

### Stage 6: Real-material inverse design

Only if Stage 5 succeeds should real chemistry be asked to reproduce the successful force response.

Potential realization families may include:

- ordered cation environments;
- fluorite / antiperovskite-derived frameworks;
- electronically separated light-element frameworks;
- epitaxial or layered confinement.

These are search directions, **not claimed solutions**.

---

## Pre-Registered Failure Conditions

The proposal is intentionally structured so that it can fail early.

### G0: Benchmark failure

If published benchmark physics cannot be reproduced and explained:

**Stop new-candidate work.**

### G1: Electronic candidate failure

If a candidate lacks favorable H-rich near-EF electronic structure or is pathologically magnetic:

**Reject the candidate.**

### G2: Pairing localization failure

If useful electron-phonon coupling cannot be associated with a reasonably identifiable subspace:

**Revise or weaken the mode-selective interpretation.**

### G3: Separability failure

If destructive escape trajectories strongly overlap the pairing-active subspace:

**Selective stabilization is probably not viable for that material family.**

### G4: Artificial-confinement failure

If every amount of confinement sufficient to suppress escape also destroys the useful pairing:

**Terminate the scaffold branch.**

### G5: Chemical-realization failure

If an ideal force tensor works mathematically but no real material can reproduce it without destroying the electronic structure:

**Report the idealized result without claiming a realizable material.**

---

## Explicit Non-Claims

This project does **not** claim:

- that a room-temperature ambient-pressure superconductor has been discovered;
- that MgAlRuH6 is stable;
- that MgAlRuH6 is superconducting;
- that MgAlRuH6 has a predicted Tc;
- that formal d7 occupancy is a universal rule;
- that the Xu et al. DOS descriptor guarantees high Tc;
- that the proposed separability threshold is a universal physical constant;
- that artificial mode-selective confinement can necessarily be reproduced by chemistry;
- that any proposed scaffold family is already known to work;
- that any original DFT, DFPT, Eliashberg, MD, PIMD, or SSCHA result has yet been produced by this project.

The narrower claim is:

> **The mode-selective stabilization hypothesis appears specific enough to be tested and falsified using existing computational methods.**

---

## Future Revision Queue

One additional methodological improvement has already been identified for a future consolidated revision:

> **Add retrospective validation of the screening pipeline against previously characterized stable, unstable, and metastable hydrides before extrapolating to new compounds.**

This would test whether the screening hierarchy can correctly distinguish known successes and failures before being trusted on novel systems.

---

## What Feedback Would Be Most Useful?

Technical criticism is strongly encouraged.

In particular:

1. Is the proposed pairing/escape subspace separation physically meaningful once strong anharmonicity is included?
2. Is there a better mathematical way to compare pairing-active fluctuations with activated escape trajectories?
3. Does the artificial force-constant perturbation cleanly isolate the hypothesis?
4. Is the revised relationship between the Xu et al. electronic-DOS criterion and the formal-d7 heuristic scientifically reasonable?
5. Is MgAlRuH6 worth screening after the proposed electronic pre-test?
6. What is the cheapest calculation that could falsify the central hypothesis?
7. Which previously studied hydrides would make the strongest retrospective validation set?

---

## AI-Use Disclosure

ChatGPT was used extensively for:

- literature synthesis;
- hypothesis exploration and criticism;
- mathematical formalization;
- organization;
- drafting;
- revision after external feedback.

The repository owner is **not** presenting himself as a trained condensed-matter physicist or materials scientist.

Every equation, proposed material, interpretation, citation, computational method, and inference should be independently checked.

The purpose of publishing the project openly is to make that scrutiny easier.

---

## Current Status

**Proposal stage only.**

The next legitimate scientific milestone is **WP0 benchmark reproduction**.

The project should not advance to expensive new-candidate calculations simply because a proposed material sounds interesting.

Evidence comes first.

---

## Documents

- 📄 **[Research Proposal v1.1](./MHX_Mode_Selective_Stabilization_Research_Proposal_v1.1.pdf)**
- 📄 **[Original Research Proposal v1.0](./MHX_Mode_Selective_Stabilization_Research_Proposal.pdf)**

---

## Collaboration

If you work in computational materials science, condensed-matter physics, superconductivity, hydrides, DFPT/EPW, electronic-structure theory, AIMD/PIMD, anharmonic lattice dynamics, or related areas and find one of the staged tests worth attempting, contributions are welcome.

You do **not** need to agree with the hypothesis.

A rigorous calculation showing that it fails would be just as valuable.

Start here:

➡️ **[WP0: Reproduce Mg2FeH6 / MgAlFeH6 benchmark](https://github.com/callmepoindexter/mode-selective-hydride-stabilization/issues/1)**

Then, only if WP0 succeeds:

➡️ **[WP1: Cheap electronic pre-screen of Mg2RuH6 / MgAlRuH6](https://github.com/callmepoindexter/mode-selective-hydride-stabilization/issues/2)**

Constructive criticism, falsification attempts, reproducible calculations, and technically grounded collaboration are welcome.
