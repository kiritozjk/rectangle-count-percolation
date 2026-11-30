# Identical Multiscale Rectangle-Count Statistics and Opposite Percolation in Stationary Random Fields

**P01 | Public research record | 30 November 2026 | Not peer reviewed**

**Jingkun Zhang (张景焜)** — Independent Researcher  
ORCID: [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527)  
with **ChatGPT (OpenAI)** — AI research collaborator.

This independent academic-results repository contains the mathematical proof companion to research draft 0.5. It establishes a dated public record of the precise statements and proofs, not a certification of worldwide novelty or exclusive ownership.

## Read the results

- [Mathematical proof note](paper/proof-note.md): exact observation-space dimension; sharp crossing-probability gaps for 2×2, 2×3 and 3×3 grids (0, 1/3, 3/5); asymptotically maximal ambiguity with a fixed positive finite-energy bound; opposite infinite percolation in stationary ergodic binary random fields with matching rectangular count laws and all prescribed finite-order site marginals.
- [Observation-space duality and minimax consequence](paper/observation-duality.md): finite-dimensional duality specialized to the same observation family.
- [Finite-energy proof details](paper/finite-energy-detail.md).
- [Exact Python verification programs](code/) and [formal certificate](lean/).
- [Verification and limitations](VERIFICATION.md).

The field pair may depend on the prescribed order. Equality means the law of each individual rectangle count, not the joint law of all counts. This construction is not finite-range dependent, and the matching site laws need not be independent.

The original 12-page typeset draft 0.5 (six figures, 21 references) and its complete reproducibility ZIP have been prepared and verified; the exact binary files are now available in the repository root and have been verified against the frozen SHA-256 checksums. [PDF](P01_Q1_research_draft_v0.5.pdf) · [Reproducibility ZIP](P01_Q1_research_draft_v0.5.zip). The Markdown proof note is a companion, not a byte-identical conversion of that PDF. See [ARTIFACTS.md](ARTIFACTS.md) for the exact frozen artifact checksums and upload status.

## Reproduction

Run the standard-library scripts from the repository root:
```sh
for f in code/*.py; do python -B "$f" || exit 1; done
```
Lean 4.19.0: from `lean/`, run `lean P01Finite.lean`. Historical compilation certifies the 2×3 rational empirical bound and its attaining witness; it does not certify the full infinite theorems.

## Attribution and research scope

Research direction and oversight: Jingkun Zhang. ChatGPT contributed substantially to mathematical exploration, proof development, computational verification, code and writing; it is credited as an AI research collaborator, not an accountable scholarly author. Prior author-identification publication: [RCR 225, 108642](https://doi.org/10.1016/j.resconrec.2025.108642) (not a current institutional affiliation or mathematical reference).

Known precedents include local porosity theory, pair-statistical ambiguity, finite-order independence and parity-conditioned crossings. No exact equivalent was located in the examined materials, but coverage is incomplete, including two relevant Quintanilla–Torquato full texts. These are self-developed research results, not claimed resolutions of a published external conjecture. No independent peer review has occurred. Original scholarly text and figures are licensed under CC BY 4.0; original Python and Lean code is licensed under MIT. See [LICENSE.md](LICENSE.md) for scope, exclusions and the frozen archive. Zenodo reports the v0.5 release as Published: [version DOI 10.5281/zenodo.24674473](https://doi.org/10.5281/zenodo.24674473). This is a repository/reproducibility archive, not a peer-reviewed journal article. Public landing-page metadata and archived bytes remain to be checked independently.
