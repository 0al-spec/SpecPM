# Claim review and sufficiency

Use the synthetic cases below to check the limits of each claim.

## Evidence labels

| Evidence | Establishes | Does not establish |
| --- | --- | --- |
| Source reading | An identified implementation path, condition, or handler | Actual event delivery, rendered pixels, or all entrypoints |
| Conditional derivation | A result if the stated geometry/contracts/preconditions hold | That runtime supplies those preconditions |
| HC / SpecPM validation | The checks supported by that identified tool/schema | Semantic composition, runtime conformance, or acceptance |
| Existing test source | What a test intends to check | That it ran or passed on the analyzed revision |
| Execution artifact | Observed behavior under its recorded revision, input, profile, and environment | Unmeasured profiles or a stronger universal guarantee |

Extraction confidence and runtime confidence are independent. An evidence path must support its associated claim; file existence alone is insufficient.

## Synthetic examples

### Conflicting profiles

A batch importer promises to reject every row with a missing identifier.
Strict mode rejects such rows. Compatibility mode generates an identifier.
Describe both branches and ask whether the exception is intended. Keep the
universal promise disputed until the owner decides.

### Parent obligations

A parser can reject a row and a store can write valid rows. Neither guarantees
that a rejected batch leaves the store unchanged. Inspect transaction ownership
and rollback at the parent. Request a test with a valid row followed by a bad one.

### Goal owned elsewhere

A requirement to hide identifiers in error messages belongs to the diagnostic
formatter and its callers. A validator that rejects identifiers cannot establish
what a downstream logger records.

### External handoff

An export queue returns a ticket. This establishes acceptance by the queue.
Leave processing and delivery unverified until the worker and recipient report
the outcome for that ticket.

## Sufficient versus excessive

A consumer should be able to answer:

- What inputs, units, ownership, prerequisites, and environment does this require?
- What outcomes, failures/absence, and side effects can occur in each relevant profile?
- Which guarantees come from children, and which require parent assembly or the host?
- Which claims are accepted, source-supported, unknown, or contradicted?

A small consumer example or scenario should be explainable through the contract alone. Trim duplicated algorithms, class inventories, and decorative boundaries. Preserve externally significant thresholds and preconditions. A transparent known mismatch is a useful result; more `MUST` statements are not a quality metric.

## Version checks

Use the current authoring checklist for `effects.sideEffects` and
`provenance.sourceConfidence`. Record the validator version and diagnostics.
A source checkout alone does not identify the executable. For unresolved
capabilities, check the consuming binding and registry before declaring a
missing provider. A manifest alone cannot establish runtime availability.
