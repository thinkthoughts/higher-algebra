# RLT-HA-001A — static formal-statement correspondence (2027-01-01)

HA-A04: **PARTIAL — favorable static correspondence; compiled types and independent review pending.** No Lean process was run, no proof was constructed or modified, no upstream work claim or review credit was requested. A01 and A03 retain their previous PARTIAL dispositions; the A02 human record remains limited. This is AI-assisted review with prior exposure, not a blind or independent review.

## Exact inputs

- HA base `ee4b1374390ea66988f0f8821793f05d5fcaeb3a`; not the moving main branch.
- [Metadata](https://github.com/thinkthoughts/higher-algebra/blob/ee4b1374390ea66988f0f8821793f05d5fcaeb3a/metadata/2.3.1.7.json) blob `373c8eb72e0a9ecf39990d67dc04914c6b3ca404` reports verified, mode derived; this is the project's assertion, not an RLT replay outcome.
- [HASpec](https://github.com/thinkthoughts/higher-algebra/blob/ee4b1374390ea66988f0f8821793f05d5fcaeb3a/HASpec/Ch02/S03/S01/I007.lean) blob `feffcdf947e0ff2d86e31e11ce18b93c8af7fb25`.
- [HABook](https://github.com/thinkthoughts/higher-algebra/blob/ee4b1374390ea66988f0f8821793f05d5fcaeb3a/HABook/Ch02/S03/S01/I007.lean) blob `0fd0917b8505cdff8493d2d9d052649b93d1c9db`.
- [Provider](https://github.com/thinkthoughts/higher-algebra/blob/ee4b1374390ea66988f0f8821793f05d5fcaeb3a/HigherAlgebra/Operad/PointedOperadTensorUnit.lean) blob `509ef298227a115f5cbc97766fca444bf81d335d`.
- Catalog blob `cd34c496df8cac0429cb90a440cdee77d3a98150` contains one matching reference row; scope-decision blob `1505e3294fc140a543697dec65fa299392a7cb04` contains no literal matching reference row. No upstream contributor claim is made.
- [Author PDF](https://www.math.ias.edu/~lurie/papers/HA.pdf), 2.3.1.7 and background: 2.1.1.8, 2.1.1.10, 2.1.1.19, 2.1.4.2–6, 2.2.5.1, 2.2.5.5, 2.2.5.13(d), 2.3.1.6. Source web text used; local byte/edition validation remains open.

## Clause-by-clause source comparison

Write E for the naturally marked E_0, P_n for the flat point over arity n, L_n = P_n ⊙ E, R_n = E ⊙ P_n, T = E ⊙ E. The following classifications describe static source alignment, not definitional equality checked by Lean.

| Obligation | Pinned specification | Classification |
|---|---|---|
| Base Fin_* and arity | FinitePointed.obj n, Option (ULift (Fin n)), none basepoint; pointed morphisms | Direct skeletal encoding, fixed common universe u |
| Inert morphisms / projections | unique preimages of ordinary elements; rho selects one element | Direct correspondence to 2.1.1.8 and inert projections |
| E_0 | W: at most one preimage per ordinary target element, nerve of WideSubcategory W; multiplicativity existential and operad predicate asserted | Direct encoding of Example 2.1.1.19, additional well-definedness assertion |
| Infinity-operad target | Quasicategory X, map p, all inert lifts, all coCartesian choices of projection edges and mapping-space product, all finite families of colors | Direct clause-level correspondence to 2.1.1.10; right mapping spaces and explicit simplicial homotopy-inverse encoding require semantic bridge review |
| Natural marking and preoperads | marked edges lie over inert morphisms; natural marks additionally require p-coCartesian edge | Direct correspondence to 2.1.4.2 and 2.1.4.5 |
| Smash | universal F with arity multiplication and prescribed pair-map law including basepoint propagation; tensor marked product over nerve of F | Direct for lexicographic smash in 2.2.5.1 and 2.2.5.5; F restricted by precise construction, not arbitrary symmetric tensor |
| Weak equivalence | for every O : SSet.{u}, instance O.Quasicategory and p satisfying the infinity-operad predicate, precomposition into naturally marked O is simplicialGeometricWeakEquivalences | Direct expression of 2.1.4.6(W), subject to checking sharp mapping-space and geometric realization bridges |
| Preferred point and projections | two isomorphisms L_1 ≅ E and R_1 ≅ E, underlying maps snd and fst | Direct corrected unit identifications, stronger explicit data than equivalence notation |
| Both arrows of corrected corollary | legs 1 weak; exists i : P_1 → E with constant vertex and l/r with left maps i tensor identity / identity tensor i | Direct corrected maps, both directions of tensor placement |
| Printed zero-arity version | P_0 shown an infinity-operad as underlying point; L_0,R_0 have maps to it; E,T lack such maps; legs 0 (not weak) | Explicit negative counterparts, not an assertion of original statement. Hom empty/nonempty also rules out the first printed unit equivalences by the mapping test; that latter negation is derived rather than separately named in the spec |
| Issue's initial-operad explanation | witness P_0 and mapping-space distinction | Sufficient alternative refutation if proof and definitions validate. Universal initiality of the two zero products is not itself the specification |
| Downstream corollaries 2.3.1.8–9 | not in this target | Out of scope |

The outer specification has a single universe parameter u and no caller-supplied univalence or additional axioms visible in its written signature. The existential multiplicative instance is constructed; the hypotheses h and ha determine F's object and point-pair behavior, and the book proof replaces F with the canonical smash by smashFunctor_eq. Checking actual universe binders and axiom closure requires elaboration, so no claim of axiom-freedom is made.

## Book-to-provider correspondence

The declared public theorem is `HABook.pointedOperadTensorUnit : HASpec.pointedOperadTensorUnit.{u}`. Its proof directly refers to the named implementation `HigherAlgebra.Operad.simplicialGeometricWeakEquivalences_precomp_pointedUnit` (provider lines 1821–1857), whose two conjuncts quantify over all marked operads and explicitly use left/right inclusion at arity 1. Its proof constructs weak equivalences for the arrow, diagonal and square inclusion using the model-category interface, obtains weak equivalence of multiplication by cancellation, and cancels multiplication from both projection isomorphisms. HABook adapts its enriched precomposition via `sharpSliceEnrichment_whiskerRight`. This is a derived provider, not a definitionally equal copy of the bundled specification.

The same provider file separately supplies `isInfinityOperad_pointZero` (1866), `nonempty_hom_pointedLeft_zero` (1949), `nonempty_hom_pointedRight_zero` (1966), `isEmpty_hom_pointedPreoperad_zero` (1983), `isEmpty_hom_pointedSquare_zero` (1995), and `not_weak_pointedLeftIncl_zero` / `not_weak_pointedRightIncl_zero` (2032/2045). The latter use a map from an empty-vertex simplicial set to a nonempty-vertex simplicial set, ruling out bijection on components. This checks a concrete falsifying target rather than merely substituting a numeral in the text.

## Inspected definition dependencies

All HA paths below read at the exact base above; blobs identify what was inspected. This is a selected definition trace, not a complete transitive proof closure.

| Path under HigherAlgebra | Git blob |
|---|---|
| FinitePointed/Defs.lean | 040bf0956e9b40607b6f5c5bbd12ded983651ac3 |
| FinitePointed/Smash.lean | 56f42969fda88ed446554369b46d7dc2b4e85ad8 |
| FinitePointed/SmashLaws.lean | 45c7c6b7e1e31271c8e3dbefe601631c71ba8059 |
| Operad/Examples.lean | ea19fc66788a9af197edbf499a78e36b75afffa0 |
| Operad/InfinityOperad.lean | d1132ba8b4970f43fe0c297ff260310c920b5361 |
| Operad/NaturalPreoperad.lean | c0cd3b829acd2a1d65e3de9992f39d0c4734ce2a |
| Operad/PreoperadSmash.lean | babf68c1cda139be70d4a3532aabefeeed3a7c1e |
| Operad/PreoperadModel.lean | 956a718ffff57efb87a567fd198412042353f27b |
| Quasicategory/MappingSpaceProduct.lean | 73fad89f52499bc16e1e748295994de54badea41 |

The locked HTT revision `4d9f02a3e067a81d4ee297dd304b4a8c05ef37fe`, `HigherToposTheory/Chapter1/SimplicialGeometricComponents.lean` blob `b6600fdf0b80c55bf2db2b0a0fed1739f64b2ee9`, defines the geometric weak-equivalence predicate using weak homotopy equivalence of realization, consistent with the source mapping-space test. The HA model theorem describes weak equivalence by precomposition into all marked operads. The model/marking and mapping-space correspondence still requires elaborated and semantic review; no alternate source interpretation is ruled out by a successful compile alone.

## Next gate

Before native execution, resolve the outstanding identity items and freeze an execution addendum with exact commands, fixtures, allowed axiom identities, resource limits, and independent checker versions. Use disposable checkout of pinned base, Lean 4.36.0 and locked dependencies, compile targeted HABook module warning-fatal, capture `#print` / fully elaborated types and `#print axioms` for spec, public book theorem, implementation and negative witnesses; verify book-to-spec and provider occurrence. Preserve original source wording and proof files. No A05–A08 result recorded.
