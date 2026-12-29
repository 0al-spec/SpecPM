# Claim review and sufficiency

Use these examples to check a recovered contract; they are observations from PhotoLoupe and PhotoExport pilots, not universal UI requirements.

## Evidence labels

| Evidence | Establishes | Does not establish |
| --- | --- | --- |
| Source reading | An identified implementation path, condition, or handler | Actual event delivery, rendered pixels, or all entrypoints |
| Conditional derivation | A result if the stated geometry/contracts/preconditions hold | That runtime supplies those preconditions |
| HC / SpecPM validation | The checks supported by that identified tool/schema | Semantic composition, runtime conformance, or acceptance |
| Existing test source | What a test intends to check | That it ran or passed on the analyzed revision |
| Execution artifact | Observed behavior under its recorded revision, input, profile, and environment | Unmeasured profiles or a stronger universal guarantee |

Extraction confidence and runtime confidence are independent. An evidence path must support its associated claim; file existence alone is insufficient.

## Three examples from the pilot

### Profile conflict

- Product goal: the lens shows the point under the finger, including outside the photo.
- Floating observation: sampling returns the supplied touch without photo-edge clamping.
- Legacy observation: sampling clamps to an inset photo rectangle.
- Draft constraints can describe both behaviors with explicit profile scope. If the product requires raw sampling in every profile, record legacy as a known mismatch.
- Review decision: accept a bounded profile exception or retain the universal requirement and plan a separate fix. Do not declare the profiles interchangeable or fix code during extraction.

### Correct parts, incomplete parent

Sampling returns a point; Placement keeps the displayed circle within a usable viewport; Lens renders its supplied sample. Their individual contracts do not ensure the same current input and coordinate space.

The parent needs coordinate adaptation, sample freshness, matching renderer/orientation, gesture teardown, and profile consistency obligations. Stopping the displayed circle at a boundary must not silently change the sample unless the profile contract specifies that behavior. Real scrolling, gesture arbitration, and frame synchronization remain runtime unknowns without execution evidence.

### Goal owned elsewhere

The broad goal “removed location must not leak through the export name” belongs to ExportNaming and the completed-export snapshot boundary. The pilot source retained the original filename stem after partial removal, while Remove All discarded it. Record the goal, observed limitation, responsible boundary, and open applicability decision. A loupe contract cannot provide that privacy guarantee; a filename test declaration cannot prove it.

## External handoff from the export pilot

Files exposes a system result callback; Photos awaits resource-creation completion; the observed Share adapter only prepares a file URL and observes sheet dismissal. These signals support different claims. Do not infer successful external delivery from presentation or dismissal, or infer actual persisted bytes from unchanged API inputs. Describe who owns the payload and how long it must remain available; best-effort cleanup is not proof of successful deletion or safe timing relative to asynchronous consumers.

## Sufficient versus excessive

A consumer should be able to answer:

- What inputs, units, ownership, prerequisites, and environment does this require?
- What outcomes, failures/absence, and side effects can occur in each relevant profile?
- Which guarantees come from children, and which require parent assembly or the host?
- Which claims are accepted, source-supported, unknown, or contradicted?

A small consumer example or scenario should be explainable through the contract alone. Trim duplicated algorithms, class inventories, and decorative boundaries. Preserve externally significant thresholds and preconditions. A transparent known mismatch is a useful result; more `MUST` statements are not a quality metric.

## Version drift found during the pilot

Use `effects.sideEffects` and `provenance.sourceConfidence` from the current authoring checklist. Validate the resulting package with the target CLI and record any version differences.

A tool checkout revision does not identify an existing compiled binary. Record the actual executable/version or digest; leave its build revision unknown when it cannot be established.

Capability declarations in one manifest did not eliminate every `required_capability_unresolved` warning in the pilot validator. Check bindings and diagnostics before inferring a missing dependency, and keep real external host requirements. A package declaration is not proof that the consuming runtime provides it.
