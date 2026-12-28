# PC-8134: Recognizing Ellipses from the Formal Mather Expansion in Inner and Outer-Length Billiards

- **Problem**: OpenPhysics Commons `PC-8134` (*Recognizing ellipses from the formal Mather $\beta$ expansion in length billiards*)
- **Author**: Bo Chen (University of Hong Kong, GitHub: `bochencs`)
- **Status**: Partial result (resolves real analyticity and full invariant grazing annulus from formal Mather-series convergence in **both** inner and outer-length billiards; proves global arbitrary-eccentricity ellipse recognition in the **inner** billiard model conditional on the September 2026 external phase-foliation/caustic-collar preprints; proves arbitrary-eccentricity second-order rigidity, nonlinear Hausdorff-local recognition near every ellipse, and global recognition for sufficiently round ellipses in the **outer-length** model alone; global recognition of arbitrary-eccentricity nonround ellipses in the outer-length model remains open)

## Main Results

1. **Real Analyticity from Formal Growth (`modules/ANALYTICITY-8134.md`)**: Proves that bounded geometric growth (convergence at rotation number zero) of the formal Mather action forces real analyticity of the smooth positive-curvature boundary in both inner and outer-length billiards.
2. **Full Invariant Grazing Annulus & Global Inner Recognition (`modules/CONVERGENCE-8134.md`)**: Converts formal convergence at zero into a full invariant caustic annulus near grazing in both models without assuming equality on any positive interval. In the inner billiard model, applying the September 24, 2026 external phase-foliation and caustic-collar classification preprints yields global recognition and congruence of every ellipse of arbitrary eccentricity from the formal Mather series alone.
3. **Second-Order Rigidity at Arbitrary Eccentricity (`modules/PROOF-8134.md`, `modules/INNER-8134.md`)**: Establishes arbitrary-eccentricity second-order infinitesimal rigidity and local finite-prefix recognition in finite-dimensional analytic families for both outer-length and inner billiards using resonances at both grazing and diameter endpoints.
4. **Outer-Length Local and Small-Eccentricity Global Recognition (`modules/LOCAL-8134.md`, `modules/OUTER-INTERVAL-8134.md`, `modules/ROUND-8134.md`)**: Proves nonlinear local recognition in Hausdorff distance near every ellipse of arbitrary eccentricity and global recognition of sufficiently round ellipses ($e < e_0$) among all smooth positive-curvature tables using the outer-length formal series alone, extending `#5517` beyond 4th/6th modes and eliminating any two-model requirement.

## Audit Scope and External Dependencies

- **Independently reviewed core**: `audit/REVIEW_CONVERGENCE_8134.md` and `audit/REVIEW_INNER_8134.md` independently verified `ANALYTICITY-8134.md`, `CONVERGENCE-8134.md`, `INNER-8134.md`, `PROOF-8134.md` (formal construction, Lemma 2, §§2–3, family consequences), and `ROUND-8134.md` (§1). As noted explicitly in `audit/REVIEW_CONVERGENCE_8134.md`, the full nonlinear local (`LOCAL-8134.md`) and near-circle global (`ROUND-8134.md`) outer-length arguments were not separately line-audited in that review and are included as companion modules.
- **External preprints (inner global recognition only)**: Global arbitrary-eccentricity recognition in the inner model applies Theorem 1.1 of the September 24, 2026 preprint *Continuous Phase Foliations Create Analytic Caustic Collars* and its companion *Rigidity of Smooth Billiards with a Continuous Caustic Collar* (hypotheses verified; proofs external).

## Repository Structure

- `paper.pdf` / `paper/main.pdf` (52 pages) and `paper/main.tex`: Self-contained manuscript combining all eight self-contained modules (including `HIERARCHY-8134.md` and `OUTER-INTERVAL-8134.md`).
- `modules/HIERARCHY-8134.md`, `modules/ANALYTICITY-8134.md`, `modules/CONVERGENCE-8134.md`, `modules/INNER-8134.md`, `modules/PROOF-8134.md`, `modules/LOCAL-8134.md`, `modules/OUTER-INTERVAL-8134.md`, `modules/ROUND-8134.md`.
- `audit/REVIEW_CONVERGENCE_8134.md` and `audit/REVIEW_INNER_8134.md`: Independent adversarial reviews.
- `scripts/check_convergence_8134.py` and `scripts/check_review_convergence_8134.py`: Exact finite verification scripts (Python standard library only).
- `trace/session_trace.jsonl` and `AI_TRAJECTORY.md`: Curated derivation and audit trajectory.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and SHA-256 checksums.

## Verification

```bash
python3 -B scripts/check_convergence_8134.py
python3 -B scripts/check_review_convergence_8134.py
```

Both scripts pass (`32` exact density-to-support coefficients, `63,085` factorial budgets, `16,806` signed cut counts, `100` nonreal double-pole tests; `555,294` tree assignments with `1,946` sharp $V-1$ cases, and `54` exact rational canonical second variations). Finite scripts verify algebraic/combinatorial steps only and do not constitute formal theorem-prover certification.
