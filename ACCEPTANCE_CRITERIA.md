# Acceptance Criteria: kritva-skill

Standard: the Kritva V2 acceptance standard, APPROVED (PD-005 and PD-006 by D-080) and controlling under Owner decision Q-OD-01 (2026-12-19); authoritative copy `common/acceptance/ACCEPTANCE_STANDARD.md` in `KritvaOS/kritva-standard`. The functional criteria AC-001 through AC-006 in section 3 are Owner-approved normative acceptance criteria for `KOS-SKILL-001`, by program decision D-209 (2026-12-07), exactly as written at the reviewed revision. This approves the criteria only; it does not accept or complete the task, award weight or credit, or constitute a release. Section 3B remains governed separately by D-195 and the preview process recorded there. The remaining specification, provisional-dependency, evidence and completion requirements in this document continue to apply.

## 1. Purpose and scope

Owns: the Skill manifest and execution contract: skill identity and version, declared capabilities, input and output schema, preconditions, lifecycle, resource and failure reporting.

Does not own: capability implementations (kritva-sense, -motion, -mind), the control plane (kritva-raas), and the platform foundation (kritva-core).

## 2. Normative dependencies

kritva-core (security interface), kritva-mind and kritva-motion (versioned contracts). Current state, as recorded in [docs/architecture/DEPENDENCY_REGISTER.md](docs/architecture/DEPENDENCY_REGISTER.md):

| Dependency | Recorded reference | State |
|---|---|---|
| kritva-core | none | UNDEFINED: the identity and role interface has no contract, task or date |
| kritva-mind | v0.1.0 preview tag at `8cc3329` (D-125, D-182) | DRAFT, PREVIEW-TAGGED; not approved or released |
| kritva-motion | v0.1.0 preview tag at `4e072fd085d60cee6ef9361a64cbc716fa709db9`, contract revision 6 (D-190) | DRAFT, PREVIEW-TAGGED; section 16 PROVISIONAL |

A preview tag identifies a revision and is not an upstream approval or release. Skill records these tags as provisional dependencies. An approved or released reference replaces them only with approval evidence and an immutable reference, as the register's review rule requires.

## 3. Functional criteria (KOS-SKILL-001; Owner-approved under D-209)

| ID | Criterion (testable) | Verified by |
|---|---|---|
| AC-001 | A skill manifest declares identity, version, capabilities used, and input and output schemas. | manifest validation tests |
| AC-002 | Preconditions are explicit and checked before execution; a failed precondition gives a defined error. | precondition tests |
| AC-003 | The skill lifecycle (loaded, running, completed, cancelled, failed) is specified and conformance-tested. | lifecycle tests |
| AC-004 | Resource use and failures are reported in defined fields. | failure-path tests |
| AC-005 | Skill orchestrates capabilities through declared interfaces only; capability repositories never depend on Skill. | dependency review |
| AC-006 | A proposal from another capability (for example a Mind result) is independently resolved, validated and authorized by Skill; a declined proposal executes nothing, and the execution report links back to the proposal. Design: [docs/design/MIND_SKILL_INTERFACE.md](docs/design/MIND_SKILL_INTERFACE.md) (proposed). | proposal-handling and traceability tests |

## 3A. Provisional parts of the criteria

The criteria above are written for the final contract. Until the upstream contracts they rely on are pinned, these parts are PROVISIONAL: they are specified, they carry no compatibility promise, and they are not frozen by a preview tag.

| Criterion | PROVISIONAL part | Waiting on |
|---|---|---|
| AC-001 | Capability identifiers and the permission mapping in a manifest | An approved capability vocabulary (ADR-003; no catalogue exists) |
| AC-002 | The trusted state source, freshness limits and re-evaluation triggers for preconditions | A trusted state interface and precondition vocabulary (ADR-004) |
| AC-005 | The Motion command, query and cancel mapping | An approved Motion contract (ADR-007; Motion section 16 is PROVISIONAL) |
| AC-006 | Principal, role and permission checks; resolving an approved release | The Core security interface (ADR-001, UNDEFINED) and the release approval registry (ADR-002, UNDEFINED) |

AC-003 (lifecycle) and AC-004 (resource and failure reporting) have no upstream wait and are not provisional. Missing or unverifiable authority fails closed for new dispatch in every case.

## 3B. What "contract reviewed and tagged v0.1.0" means for V2-M1-SKILL-001

The V2-M1 exit condition for Skill is read as a preview, in the same way as D-182 (Mind) and D-190 (Motion). It is met when all of the following hold:

1. The contract package is merged: a contract document, a manifest schema, an execution report schema, error codes and a conformance test plan covering AC-001 to AC-006. It is a specification: no runtime, and the unit, integration and regression gates stay NOT_IMPLEMENTED until KOS-SKILL-002.
2. Every part listed in section 3A is marked PROVISIONAL in the contract itself, and the contract says that a preview tag does not freeze a PROVISIONAL section.
3. The owner reviews the package in the interim role of D-047, and the review record says it is not independent review.
4. A program decision approves the preview interpretation, after the contract exists.
5. An annotated `v0.1.0` tag is created on the merge commit only after the merge and green required checks. The tag message names the completion record, the commit, the checks and the decision, and states that it is a preview of a draft contract.
6. A completion record for V2-M1-SKILL-001 states the evidence, the deferred work (section 3A) and the approvals.

The tag does not approve the contract, does not make Skill a released dependency of anything, does not claim executable Mind or Motion integration or an approved security-authority integration, and does not close the program milestone V2-M1.

## 4. Interface and API compatibility

The contract defines inputs, outputs, error handling, versioning and lifecycle, with time and units stated. Contracts are versioned independently of program phases. Depends on core, mind and motion contract versions; capability repositories must not depend on skill.

## 5. Test gates

| Gate | Command | Required result | State |
|---|---|---|---|
| Unit | `make test-unit` | all pass | NOT_IMPLEMENTED until KOS-SKILL-002 (Manifest validation and lifecycle conformance tests) |
| Integration | `make test-integration` | all pass, real dependency boundaries | NOT_IMPLEMENTED |
| Regression | `make test-regression` | all pass, suite unchanged by the change | NOT_IMPLEMENTED |
| Structure | `make check` | planning files present, commit checker self-test passes | implemented |

An unimplemented gate is reported as NOT_IMPLEMENTED and is never counted as a pass. No coverage threshold is set; one needs an approved decision.

## 6. Specialised gates

Determinism and error-path behaviour apply to every criterion above. No hardware-in-loop or physical validation applies: any such claim stays gated on program milestone V2-M6 (HOLD).

## 7. Evidence requirements

Immutable commit SHAs, CI run IDs for secret-scan, commit-message-check and the test gates, and the review record against the closing commit.

## 8. Definition of Done

As in the program standard section 1: stable task ID, merged through the approved PR, required checks green on the exact closing commit, reviews recorded, documentation and changelog updated, immutable evidence, no blocker converted into a pass.

## 9. Known limitations and exclusions

- No implementation exists; criteria are not yet testable by automated gates (gates listed NOT_IMPLEMENTED).
- The parts in section 3A stay PROVISIONAL until the upstream contracts exist; Core has no registered task or date for its interface.
- The architecture and safety reviewer roles are held by the owner on an interim basis (program decision D-047, resolving PD-007); independent review is not yet in place.
- Licence: Apache-2.0, confirmed by the owner (program decision D-064, closing PD-013).

## 10. Change control

Accepted criteria are never edited. A change is a new criteria version with its own review; accepted evidence keeps the version it was produced under.
