# RLT-HA-001A — AI-assisted source comparison (2027-01-01)

Status: HA-A03 **PARTIAL**; HA-A01 still PARTIAL; sealed HA-A02 human reading is limited/inconclusive. This is an AI-assisted interpretation after reveal, not a new independent human check, a Lean replay, or a public erratum verdict.

## Provenance

- Registration: `087b22aa35592edb65d5e0f1378e7262c43f0846`; human reading sealed at `4ba6ba5a5f2251ff43e0d2e3bb5ca9967d9c4004`.
- [Author PDF, p. 245](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=245): web text of Corollary 2.3.1.7 agrees with the screenshot, including arity zero in the inclusion and both displays. The owner-reported local SHA-256 is `112b145a95a62daefb8275851cac9ab6430004cfc8f751a33a8d981fd7ad68c3`. The web text is not a byte-level authentication of that local PDF; the local edition/page check remains incomplete.
- [Issue #4442](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4442): exact API title and body were hashed as UTF-8, matching both preregistered SHA-256 values; update timestamp and zero comments also match.
- [Detailed note](https://github.com/higher-category-formalization/.github/blob/c722ed3d1bf66baf367dbe6fe934555c20ba4afa/data/entries/ha/2.3.1.7.md) blob `71b707723c815ac1485d1ee70f4bb88e786edc0c`; [guide summary](https://github.com/higher-category-formalization/.github/blob/c722ed3d1bf66baf367dbe6fe934555c20ba4afa/profile/finding/ha.md) blob `7634cd95b77fb397b3b534b671694c860b82380a`. Both match registered pins.

## Mathematical reading

Here the angle-bracket numeral labels a finite pointed set: <0> has only the basepoint; <1> has one non-basepoint in addition to its basepoint. Neither denotes the integers. Notation 2.2.5.1 identifies the smash of <m> and <n> with <mn>; Remark 2.2.5.2 describes the monoidal structure. Thus <m> smashed with <1> preserves <m>, whereas smashing with <0> collapses the arity to zero. Proposition 2.2.5.13(d) separately identifies the tensor unit of the infinity-category of operads with a fibrant replacement of the singleton preoperad at <1>.

The printed inclusion in 2.3.1.7 uses <0> as though it yielded the unit identifications. Substituting <1> in all three singleton occurrences repairs that specific mismatch. The subscript zero in E_0 is a different piece of notation and stays unchanged. Proposition 2.3.1.6 gives the weak-equivalence comparison with the smash of E_0 with itself; the maps induced by the <1> inclusion compose with the comparison to the identity under the unit identifications, suggesting the corrected weak equivalences by two-out-of-three.

At arity zero the raw product has no objects over <1>, whereas E_0 has a color. The issue further argues, using contractibility of zero-arity fibers of target operads, that the raw product represents the initial operad; the raw fiber observation by itself is not a proof about all weak equivalences. This model-category argument is not separately formalized or independently replayed here.

## Separate dispositions

| Record | Disposition | Scope |
|---|---|---|
| Issue #4442 | Supported on the unit correction; partial on the complete weak-equivalence/refutation argument | Direct source cross-check of 2.2.5.1, 2.2.5.13(d), 2.3.1.6 and 2.3.1.7. |
| Detailed note | Supported on the same arity distinction; partial overall | Also flags missing tensor superscript in the second display, visible in the PDF text; no claim of exhaustive source proof. |
| Guide | Partial | Same unit correction supported; the claims about mounted Lean proofs/refutations and localization applications are reported by the guide, not certified in this stage. |

Remaining: byte-level source identity, formal statement correspondence at A04, native and independent replay and controls at A05–A07, independent review and approval at A08. No upstream comment or review credit is authorized or submitted.
