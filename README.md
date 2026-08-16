# Mode-Selective Stabilization of Metastable High-Tc Hydrides

**Status:** Open research hypothesis / proposed computational research program  
**Primary document:** [Full research proposal (PDF)](./MHX_Mode_Selective_Stabilization_Research_Proposal.pdf)

## Purpose

This repository hosts an AI-assisted, falsifiable research proposal concerning metastable high-temperature hydride superconductors.

The central question is:

> **Can the nuclear motions responsible for strong electron-phonon pairing be sufficiently separated from the nuclear motions that cause hydrogen diffusion, H-H dimerization, or structural reconstruction that the destructive coordinates can be selectively stiffened without destroying the useful pairing?**

This repository does **not** report a discovery, synthesis, or new first-principles result. The calculations described in the proposal have not yet been performed by this project.

## Core idea

The proposal distinguishes two nuclear subspaces:

- **G:** pairing-active phonon modes carrying most of the electron-phonon coupling.
- **B:** escape/reconstruction directions derived independently from actual failure trajectories.

The hypothesis is useful only if G and B are not too strongly overlapping.

The proposed computational test is to identify both subspaces, quantify their overlap, then artificially stiffen only the destructive component outside the pairing-active subspace. A confinement sweep would test whether kinetic retention can improve while most of the original pairing strength survives.

If the stabilization required to block escape also destroys the relevant electron-phonon coupling, the central strategy fails.

## Proposed research sequence

1. Reproduce published benchmark hydride calculations.
2. Identify the pairing-active phonon subspace from mode-resolved electron-phonon coupling.
3. Identify dominant escape directions using AIMD/PIMD and reaction-path methods.
4. Quantify overlap between pairing and escape coordinates.
5. Apply a controlled artificial restoring-force perturbation outside the pairing subspace.
6. Recalculate superconducting and kinetic properties across a confinement sweep.
7. Build a Pareto frontier between retained pairing/Tc and improved kinetic stability.
8. Only if the artificial test succeeds, investigate whether real chemistry can approximate the required anisotropic force response.

## Diagnostic material

The proposal includes **ordered MgAlRuH6** as a diagnostic 4d candidate for a separate formal-d7 screening idea. It is not claimed to be stable or superconducting. A negative calculation is an acceptable and informative outcome.

## Explicit non-claims

- No room-temperature superconductor has been discovered.
- No new compound has been synthesized by this project.
- No original DFT, DFPT, Eliashberg, MD, PIMD, or SSCHA results are claimed yet.
- The formal-d7 motif is a screening hypothesis, not an established rule.
- The proposed separability threshold is operational, not a universal physical constant.
- Artificial mode-selective confinement is a computational test, not proof that a real chemical scaffold exists.

## What feedback would be most useful?

Technical falsification is the goal. In particular:

1. Is the proposed pairing/escape subspace separation physically meaningful once strong anharmonicity is included?
2. Is there a better mathematical overlap metric?
3. Does the proposed artificial force-constant perturbation cleanly test the intended hypothesis?
4. Is the formal-d7 framing useful or misleading?
5. Is MgAlRuH6 a sensible diagnostic candidate?
6. What is the cheapest calculation that could falsify the central idea?

## AI-use disclosure

ChatGPT was used extensively for literature synthesis, hypothesis exploration and challenge, mathematical formalization, organization, and drafting. The repository owner is not presenting himself as a trained condensed-matter physicist or materials scientist. Every equation, proposed material, interpretation, citation, and computational strategy should be independently checked.

## Current status

**Proposal stage only.** The next legitimate milestone is benchmark reproduction before any novel candidate is treated as a result.

### Full proposal

📄 **[Read the complete research proposal](./MHX_Mode_Selective_Stabilization_Research_Proposal.pdf)**

Constructive criticism, falsification attempts, and technically grounded collaboration are welcome.
