# AI Trajectory and Verification Summary (`PC-8134`)

- **Contributor**: Bo Chen (University of Hong Kong, `bochencs`)
- **AI models and settings**: GPT-6 series
- **Scope**: Partial result for `PC-8134` covering analyticity and full grazing annulus from formal Mather-series convergence in both inner and outer-length billiards, global inner ellipse recognition (conditional on September 2026 external preprints), and outer-length arbitrary-eccentricity second-order rigidity, local Hausdorff recognition, and small-eccentricity global recognition. Global arbitrary-eccentricity recognition in the outer-length model remains open.

## Derivation and Audit Workflow

1. **Problem and prior-work audit**: Checked the official `PC-8134` card, sign-convention challenge `#8057`, earlier submission `#5517` (4th/6th modes of nearly round ellipses), Baracco–Bernardi–Fierobe (`arXiv:2504.11915`), Huang (`arXiv:2610.24848`), Sorrentino (`arXiv:1309.1008`), and the September 2026 caustic-collar preprints.
2. **Second-order rigidity & local/round outer recognition (`PROOF-8134.md`, `INNER-8134.md`, `LOCAL-8134.md`, `ROUND-8134.md`)**: Established double-pole resonance extraction and endpoint inversion for arbitrary eccentricity in both models, then proved Hausdorff-local recognition and small-eccentricity global recognition from a single formal action.
3. **Analyticity and grazing annulus from formal convergence (`ANALYTICITY-8134.md`, `CONVERGENCE-8134.md`)**: Derived boundary real analyticity via factorial derivative induction and tree-cut budgets, then constructed an exact complex action and full invariant grazing annulus across all resonances.
4. **Two independent reviews & exact checks (`audit/REVIEW_CONVERGENCE_8134.md`, `audit/REVIEW_INNER_8134.md`)**: Verified `ANALYTICITY-8134`, `CONVERGENCE-8134`, `INNER-8134`, `PROOF-8134` (§§2–3, Lemma 2, family consequences), and `ROUND-8134` (§1); ran `scripts/check_convergence_8134.py` and `scripts/check_review_convergence_8134.py` (passing all `32 + 63,085 + 16,806 + 100` and `555,294 + 54` exact checks).
5. **Trace (`trace/session_trace.jsonl`)**: Contains 16 chronological target-only events unwrapped and scrubbed for public release.
