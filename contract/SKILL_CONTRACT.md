# Kritva Skill Contract 0.1.1-draft

**Task:** KOS-SKILL-001 — Skill manifest and execution contract  
**Status:** PROPOSED specification; not approved or released  
**Contract version:** 0.1.1-draft (revision history in section 12)  
**Schema dialect:** JSON Schema Draft 2020-12  
**Owner decision basis:** functional criteria AC-001..AC-006 approved under kritva-program D-209 (2026-12-07); M1 preview interpretation remains governed separately by D-195.

> This document is a specification draft produced to satisfy the document package requirement in ACCEPTANCE_CRITERIA.md section 3B. It does not establish an approved upstream interface, authorize runtime implementation, authorize a preview tag, accept KOS-SKILL-001, award credit, or close V2-M1. Normative approval and independent review are not claimed.

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHOULD**, **SHOULD NOT**, and **MAY** express the intended contract requirements if and when this draft is approved. They do not make this PROPOSED document an approved interface.

## 1. Scope and design boundaries

Kritva Skill defines the artifact and behavior contract for a Skill manifest, proposal evaluation, release resolution, authorization checks, preconditions, execution lifecycle, capability orchestration, failure reporting, resource reporting and execution provenance.

Skill owns:
- stable Skill identity and version declaration;
- manifest input/output schema declarations;
- independent proposal validation and disposition;
- release selection and authorization enforcement at the Skill boundary;
- Skill lifecycle and sequential orchestration;
- execution events and the consolidated report.

Skill does not own:
- identity issuance, authentication infrastructure or role administration;
- the release approval registry or its governance authority;
- implementation of Sense, Mind, Motion, Core or another capability;
- robot/platform emergency-stop or independent safety enforcement;
- Control Plane private implementation;
- hardware validation, physical safety certification or actuator behavior.

Core's current security documentation explicitly says Core does not authenticate entities and that component identity and capability metadata are not credentials or authorization evidence. This contract therefore does **not** define a Core identity API or imply that Core supplies RBAC. A future trusted platform security boundary must be separately specified and approved before the security-dependent parts below can be treated as normative.

## 2. Versioning and identity

The following identifiers are distinct and MUST NOT be conflated:

| Item | Meaning | Example / form |
|---|---|---|
| `skill_id` | Stable logical identity of one Skill, unchanged across its releases | Lowercase dotted identifier; proposed grammar is in section 3 |
| `skill_version` | Version of one immutable Skill release | SemVer `MAJOR.MINOR.PATCH`; no pre-release selector in the initial Mind proposal |
| Release identity | Immutable identity of one published artifact | Six fields in section 2.1 |
| `contract_version` | Version of this Skill contract understood by a producer/consumer | SemVer; this draft is `0.1.1-draft`, and each schema accepts only that version |
| Schema `$id` | Identifier of an individual JSON Schema artifact | URN ending in the schema's contract draft version |

A Skill version does not version this contract. A JSON Schema URN identifies a schema artifact; it is not a network endpoint.

### 2.1 Immutable release identity

A release identity contains exactly the following identity fields:

1. `skill_id`
2. `skill_version`
3. `manifest_digest`
4. `package_digest`
5. `source_revision` — full immutable source commit SHA
6. `release_reference` — immutable release/tag reference

Digests use `sha256:<64 lowercase hexadecimal characters>`. An artifact's contents MUST NOT be changed after its release identity is established. A content change requires a new identity. Repository publication or a tag alone MUST NOT be treated as permission to execute.

The registry's approval state and its approval evidence are separate from this six-field release identity. An exact immutable release is eligible for resolution only when a trusted approval authority has recorded that exact identity as `APPROVED`. The registry interface and authority remain PROVISIONAL (section 6).

### 2.2 Identifiers, time and units

- Identifiers are case-sensitive strings. The common identifier character set proposed for cross-repository references is `A-Z a-z 0-9 . _ : -`, length 1 to 128.
- `skill_id` uses the proposed lowercase dotted form shared with the current Mind draft: `^[a-z][a-z0-9_]{0,31}(\\.[a-z0-9_]{1,32}){0,3}$`. This is subject to joint Mind/Skill review.
- Timestamps are RFC 3339 date-time strings. Duration values carry units in their field names, initially milliseconds (`duration_ms`).
- Numeric values MUST be finite. A validator MUST reject NaN and infinities.
- Digest algorithms and digest scope MUST be explicit. A digest is not a signature or proof of authority.

### 2.3 Version constraints

The current Mind draft defines the following closed selector grammar, which Skill proposes to adopt:
- exact: `1.2.3`;
- caret: `^1.2.0` (same MAJOR for non-zero MAJOR; same MINOR for 0.x);
- range: `>=1.2.0 <2.0.0`.

Wildcards, mutable tags such as `latest`, and pre-release versions are excluded from this selector grammar. A selector only filters releases already held by the consumer; it is neither a pin nor an approval.

Edge cases (joint review kritva-mind#48, item 4; conformance cases CT-028 and CT-029):
- for MAJOR 0, a caret holds MAJOR and MINOR only: `^0.0.3` matches `0.0.4` and `0.0.99` but not `0.1.0` (this differs from npm, which would hold PATCH as well);
- a range whose lower bound is not strictly below its upper bound (for example `>=2.0.0 <2.0.0`) is invalid; the proposal violates a required semantic rule and is DECLINED with `SKILL_RESULT_MALFORMED`;
- a pre-release release identity is never selected by any selector, so a pre-release Skill release cannot be reached through a Mind proposal.

The grammar text matches the current Mind draft; it stays PROVISIONAL only in the sense that the Mind contract itself is not approved.

## 3. Skill manifest (AC-001)

The manifest is a JSON object validated against [manifest.schema.json](manifest.schema.json), using JSON Schema Draft 2020-12. Unknown top-level fields are rejected. The manifest declares:

| Field | Requirement | Meaning |
|---|---|---|
| `skill_id` | Required | Stable logical identity |
| `skill_version` | Required | SemVer release version |
| `contract_version` | Required | Skill contract version the manifest follows |
| `summary` | Required | Human-readable purpose; not an authority statement |
| `capabilities` | Required | Declared capability identifiers and versions |
| `input_schema` | Required | Embedded JSON Schema 2020-12 for invocation parameters |
| `output_schema` | Required | Embedded JSON Schema 2020-12 for successful output |
| `preconditions` | Required; may be empty | Skill-owned precondition declarations |
| `permission_requirements` | Required | Permission requirements; vocabulary and mapping are PROVISIONAL |
| `resource_limits` | Required; may be empty | Declared limits with explicit units |

The input and output schemas MUST themselves be valid JSON Schema Draft 2020-12 schemas with stable `$id` values. A Skill MUST validate inputs against the exact manifest version selected for the run. Unknown invocation properties are rejected unless the embedded input schema explicitly allows them. Output is validated against the same immutable manifest's output schema.

### 3.1 PROVISIONAL — capability identifiers and permission mapping (AC-001)

The capability vocabulary, identifier grammar, capability version semantics, permission mapping and approval process are **PROVISIONAL**. No catalogue is approved by this document. The illustrative identifiers in ADR-003 are examples only and MUST NOT be treated as approved catalogue entries.

The manifest schema reserves `capabilities[].capability_id`, `capabilities[].version`, and `capabilities[].required_permission_ids`. Their exact grammar and permission semantics MUST be aligned with the approved capability vocabulary before they can be frozen. A capability declaration is descriptive metadata; it does not grant the invoking principal permission.

### 3.2 Permission requirements

The manifest may declare permission requirements for invocation, cancellation and capability operations. Permission identifiers and scope are represented as declarations only. The actual permission vocabulary, scope grammar, principal identity representation and role-to-permission mapping are **PROVISIONAL** under section 6. A manifest cannot grant itself permission, and Mind-supplied identity, role or permission claims are never trusted.

## 4. Mind proposal intake and disposition (AC-006)

A Mind result is an untrusted proposal, not an instruction or authorization. Skill independently validates the result envelope, proposal identity, compatible Mind contract version, requested Skill identity/version selector, parameters, release eligibility, authorization and preconditions.

The initial Skill eligibility policy follows ADR-005:
- only a Mind result with status `COMPLETED` is eligible for proposal evaluation;
- proposals in `PARTIAL`, `FAILED`, or `CANCELLED` results are not executable;
- each proposal in an eligible result is evaluated independently;
- the proposal disposition is `RECEIVED` followed by `CLEARED` or `DECLINED`;
- a `DECLINED` proposal MUST result in no Motion dispatch;
- `CLEARED` means Skill's eligibility checks passed; it does not mean Motion admitted a command or that execution started.

Mind's `priority`, `rationale`, `uncertainty`, precondition text and any Mind-side parameter validation are advisory and MUST NOT grant execution authority. Mind's `precondition.expression` is descriptive and is not evaluated by Skill; an optional `precondition_id` may identify a Skill-manifest precondition after the vocabulary is approved.

The Mind result fields are mapped as reviewed in kritva-mind#48 (section 11). Skill records the Mind result `status` in every report (`mind_result_status`), so a proposal declined with `SKILL_RESULT_STATUS` can be traced from the report alone, and optionally the result's `created_at`. `context_ref` has exactly the Mind shape `{context_id, revision}` (identifier, and integer of at least 1) with no other members. Proposal identifiers MUST be unique within a result under the current Mind draft's semantic rule. The mapping is normative for this draft; compatibility with a future approved Mind contract is still to be confirmed against that contract.

**Proposal source.** In this draft the only proposal source is a Mind result. In the execution-report schema, `source` is `$defs.mindProposalSource`: its `kind` is the constant `MIND` and the Mind result fields above are required. A Skill run that does not start from a Mind proposal (for example a request from an operator or from another capability) therefore cannot be reported under this draft. AC-006 names a Mind result as its example; any other source needs its own `source` variant with its own required fields, added by a later contract revision.

### 4.1 Multiple CLEARED proposals

Disposition is per proposal. It does not establish ordering, scheduling, serialization across runs or concurrency when one Mind result contains multiple `CLEARED` proposals. For determinism, Skill evaluates proposals and emits their reports in the Mind order (`priority` ascending, then `proposal_id`); that order is an evaluation and reporting order only, never an execution order. The Mind convention is not adopted as an execution scheduling rule. Cross-proposal scheduling remains OPEN for later program work (V2-M5); no cross-proposal order or concurrent dispatch is implied. The matching Mind wording change (Mind `SEMANTICS.md` section 4: a consumer that ranks proposals must use this order, and Mind requires no consumer to rank or schedule) is an upstream item of kritva-mind#48.

## 5. Release resolution and authorization

A proposal's version selector is resolved only against immutable release identities that the trusted approval authority reports as `APPROVED`. No implicit fallback to an unapproved, prerelease, mutable or merely locally installed artifact is allowed. Skill records the exact selected release identity and approval evidence reference.

Selection rule: among the held, `APPROVED`, non-pre-release releases that the selector matches, Skill selects the highest version by SemVer precedence. When the proposal has no `version_constraint`, every held, `APPROVED`, non-pre-release release of the `skill_id` matches, and the same highest-version rule applies. When nothing matches, the proposal is DECLINED with `SKILL_VERSION_UNAVAILABLE` (CT-023, CT-030).

Authorization is separate from release approval:
- release approval answers whether an exact Skill artifact is eligible for execution;
- principal authorization answers whether the caller may invoke that Skill and its required capabilities in the applicable scope;
- preconditions answer whether the required runtime facts currently hold;
- Motion admission answers whether a particular Motion request is admitted under Motion's own contract;
- independent robot/platform safety remains outside Skill.

### 5.1 PROVISIONAL — principal, role, permission and Core/platform boundary (AC-006)

The trusted principal representation, role-assignment source, authentication assurance, permission identifiers, scope grammar, freshness, revocation and failure behavior are **PROVISIONAL**. The current Core architecture explicitly does not authenticate entities and does not provide an authorization boundary. This contract therefore specifies no Core API, identity assertion structure, credential or role lookup endpoint.

Until an approved upstream trust interface exists, a Skill implementation MUST fail closed for new dispatch whenever required authority cannot be verified. This draft's high-level RBAC direction in ADR-001 does not create a deployable authorization mechanism.

### 5.2 PROVISIONAL — release approval registry (AC-006)

The release approval registry's public interface, approval authority, record schema, query semantics, availability, cache policy, freshness and revocation protocol are **PROVISIONAL**. Skill MUST NOT infer `APPROVED` from a repository tag, package availability, a compatibility result, a capability claim or a Mind proposal. The registry must attest to the exact six-field release identity in section 2.1.

### 5.3 Authorization checks

The intended flow is:
1. preserve the proposal and Mind provenance;
2. resolve the requested immutable Skill release;
3. verify release approval and digests;
4. obtain trusted principal and role information through the approved platform boundary;
5. evaluate required permissions and scope;
6. validate parameters and preconditions;
7. re-check required authority and release eligibility immediately before `LOADED -> RUNNING`;
8. re-check before each subsequent Motion dispatch.

Missing, denied, stale or unverifiable authority MUST prevent new dispatch. The exact checks and evidence references are provisional until the upstream trust interface is approved.

## 6. Preconditions (AC-002)

A manifest precondition declares an identifier, human description and a machine-evaluable check. The check must use a governed vocabulary and a trusted state interface; free-form text or Mind's expression is never executable.

Each evaluation has exactly one outcome:
- `SATISFIED` — the check is established from valid trusted state;
- `NOT_SATISFIED` — the check was evaluated and its condition did not hold;
- `UNKNOWN` — required state was missing, stale, unavailable, inconsistent or unverifiable.

Only `SATISFIED` permits progression. Both `NOT_SATISFIED` and `UNKNOWN` block execution. Skill records the precondition ID, outcome, evaluation timestamp, relevant evidence reference and reason code. A successful check is not a physical safety validation; platform/robot safety and Motion checks remain independent.

### 6.1 PROVISIONAL — trusted state source, freshness and re-evaluation (AC-002)

The precondition vocabulary, trusted state interface, source identity, freshness limits, clock model, stale/future timestamp rules, cache policy and re-evaluation triggers are **PROVISIONAL**. This draft does not define a wire schema for trusted state or assume Core supplies it. A check that cannot be evaluated from an approved trusted source returns `UNKNOWN`; it MUST NOT silently pass.

The exact checks to repeat during execution, their frequency and their timeout budgets remain to be determined from the approved upstream interfaces. Until then, the contract imposes a fail-closed rule for new dispatch, not an invented polling protocol.

## 7. Skill lifecycle and Motion orchestration (AC-003, AC-005)

### 7.1 Skill lifecycle

The Skill run lifecycle is distinct from proposal disposition and from Motion's command lifecycle:

`LOADED -> RUNNING -> COMPLETED | CANCELLED | FAILED`

A failed start-time authorization or release-eligibility re-check adds:

`LOADED -> FAILED`

Definitions:
- `LOADED`: manifest and execution context are prepared; no Motion execution is implied.
- `RUNNING`: Skill execution has started and may dispatch declared capability operations.
- `COMPLETED`: the Skill operation completed successfully under its declared contract.
- `CANCELLED`: an authorized cancellation completed and all required termination outcomes are confirmed.
- `FAILED`: an execution failure, start-time denial, safety interruption or unresolved required termination occurred.

Terminal states never transition to another state. A start-time denial before any Motion dispatch uses `termination_status=NOT_REQUESTED`. `CANCELLED` requires `termination_status=CONFIRMED`. `UNRESOLVED` MUST remain explicit and MUST NOT be represented as a successful stop.

### 7.2 PROVISIONAL — Motion command, query and cancellation mapping (AC-005)

The mapping from Skill operations to Motion command submission, command query, cancellation, controlled stop, idempotency and terminal outcomes is **PROVISIONAL**. Motion's current v0.1.0-draft contract includes an identity assertion whose format is itself provisional pending an upstream trust contract. The current draft's command/state semantics are not approved or released interfaces.

Skill and Motion lifecycles MUST remain distinct. Skill MUST NOT equate a Skill `RUNNING` state with Motion admission or Motion execution confirmation. Skill MUST NOT infer that a cancellation request means a command stopped. An active Motion command is handled only as the approved Motion/platform safety contract requires; abrupt termination is not assumed safe.

#### 7.2.1 Draft mapping rules from the joint review (kritva-motion#76)

These rules are part of the PROVISIONAL mapping. They are written against Motion contract revision 6 (v0.1.0-draft) and are re-checked when Motion's contract is approved.

1. **Request identity and idempotency.** For each dispatched step Skill derives `client_request_id` deterministically as `<execution_id>:<step_seq>` within the shared identifier character set, and reuses it on every retry of that step, so a retry after a lost admission reply is answered from Motion's idempotency record and never creates a second command. Reliance on Motion idempotency stays PROVISIONAL until the client identity it is scoped to (the Core security interface) exists.
2. **What is recorded.** Each operation outcome records `client_request_id`, Motion's `command_id`, `config_version`, `config_digest` and `idempotent_replay` when Motion returns them (section 8; report schema `operationOutcome`).
3. **Admission and lifecycle are separate fields.** `admission_result` is `NOT_DISPATCHED`, `ACCEPTED` or `REJECTED`; `motion_lifecycle_state` is Motion's own state (`ACCEPTED`, `RUNNING`, `COMPLETED`, `CANCELLED`, `FAILED`). A Motion `FAILED` with reason `TERMINATION_UNCONFIRMED` is recorded with that reason code, and the run's `termination_status` is `UNRESOLVED`.
4. **Cancellation.** A Skill cancellation issues Motion `CANCEL` for Skill's own active `command_id`. It is `CANCELLED` only when Motion confirms the target `CANCELLED`; if Motion ends the target `FAILED` (for example a fault during termination), the Skill run is `FAILED`, even though Skill asked to cancel.
5. **STOP.** Skill uses Motion's target-level `STOP` only when the manifest declares it and authorization permits it. Emergency stop stays outside Skill (section 7.4).
6. **Priority.** Skill never forwards a Mind `priority` into a Motion command; it omits Motion's `priority` field, because Motion v0.1.0 admits only its configured default.
7. **Timing.** The 0.1.x manifest has no step model, so Skill sets neither `deadline_ms` nor `execution_timeout_ms` and Motion applies its configured defaults. Per-step timing is deferred to the contract revision that introduces steps.

### 7.3 Initial orchestration model

The initial architectural model is sequential within one Skill run:
1. validate a step and its declared capability;
2. evaluate all required preconditions;
3. submit one capability operation through its declared interface;
4. observe the contractually defined admission and execution outcomes;
5. await its terminal outcome before dispatching the next step;
6. stop subsequent dispatch after rejection, failure, cancellation or unresolved outcome.

Concurrent or coordinated Motion dispatch is excluded unless a later approved Motion contract and a matching Skill contract revision define it. This sequential model does not define order across multiple CLEARED Mind proposals (section 4.1).

### 7.4 Cancellation and safety boundary

Cancellation is an authorized request to stop further dispatch and handle any active operation under the approved Motion/platform contract. Skill MUST NOT treat emergency stop as an ordinary Skill cancellation API. The independent safety mechanism MUST NOT depend on Skill being responsive. Reports distinguish a stop initiated by Skill from a stop observed from platform/independent safety.

## 8. Execution events and consolidated report (AC-004, AC-006)

Skill maintains an append-only execution-local event history and a consolidated report for each proposal considered, including declined proposals. Corrections to prior event facts are appended as attributable corrective events; prior events are not silently overwritten.

An event carries a stable event identifier, execution identifier, monotonically increasing execution-local sequence, timestamp, event type and relevant source/evidence references. The required event categories are enumerated in ADR-008; the first schema release must preserve distinctions for authorization, release eligibility, preconditions, lifecycle transitions, Motion outcomes, revocation, cancellation, safety stop, faults and terminal status.

The consolidated report records:
- Mind result, request, context and proposal provenance;
- requested Skill and exact resolved release identity, when one was resolved;
- disposition and reason;
- authorization and release-eligibility evidence references;
- precondition outcomes;
- Skill lifecycle, timestamps and duration;
- Motion/capability operations, outcomes, completed and undispatched steps;
- errors, partial effects and recovery/operator-intervention information where known;
- resource values and their evidence classification;
- output/evidence reference and digest;
- event-history reference and digest.

### 8.1 Resource and failure reporting (AC-004)

Resource records distinguish:
- `MEASURED` — an actual measurement with its measurement source;
- `ESTIMATED` — an estimate, never represented as a measurement;
- `DECLARED_LIMIT` — a limit declared by the manifest;
- `UNAVAILABLE` — value not measured or not available.

Every resource value carries an explicit unit. Missing measurement is not zero. Detailed resource telemetry and metering infrastructure are outside this specification task.

Errors use the Skill error-code namespace in [ERROR_CODES.md](ERROR_CODES.md). An error record carries a code, severity, non-normative human message and optional structured detail. Consumers branch on the code, never message text.

### 8.2 Mind result digest (joint review kritva-mind#48, item 7)

`mind_result_digest` is SHA-256 over the RFC 8785 (JSON Canonicalization Scheme) serialization of the complete Mind result object as received, with `scope` `mind-result`. Two parties holding the same result therefore compute the same digest. Mind's own per-reference digests are strings of the form `sha256:<hex>`; a Skill digest object `{algorithm: "sha-256", value: <hex>, scope}` and a Mind string `sha256:<hex>` denote the same hash when the hex values are equal. Skill copies Mind's per-reference digests unchanged when it cites them and never recomputes them.

## 9. Compatibility and dependency rules

- Skill consumes only declared, versioned public interfaces; it MUST NOT consume upstream repository internals.
- A Mind proposal never creates an execution dependency or grants authority.
- A capability declaration never grants permission.
- Skill MUST preserve the exact immutable release and contract versions used for each report.
- A breaking change to a required field, lifecycle transition, error meaning, unit or security boundary requires a MAJOR contract version change, a changelog entry and an approved decision.
- Adding an optional field or a backward-compatible enum value may be MINOR only after compatibility review; it is not automatically safe.
- A patch change is limited to corrections that do not change contract semantics.

The Mind and Motion drafts listed in ACCEPTANCE_CRITERIA.md are not approved dependencies. The Core identity/role interface is UNDEFINED. This contract makes no claim of executable integration with Mind or Motion and no claim of an approved security-authority integration.

## 10. Explicit provisional sections, preview handling and exclusions

The following sections are **PROVISIONAL**, as required by ACCEPTANCE_CRITERIA.md section 3A:

| AC | Contract section | Provisional content | Required upstream closure |
|---|---|---|---|
| AC-001 | 3.1 | Capability identifiers and their version vocabulary | Approved capability vocabulary and governance |
| AC-001 | 3.1–3.2 | Capability-to-permission mapping and permission identifiers | Approved capability permission mapping |
| AC-002 | 6.1 | Trusted state source and state representation | Approved trusted state interface |
| AC-002 | 6.1 | Freshness limits, clock semantics and stale-state rules | Approved freshness policy and source guarantees |
| AC-002 | 6.1 | Preconditions vocabulary and re-evaluation triggers | Approved precondition vocabulary and runtime interface |
| AC-005 | 7.2 | Motion command, query, cancellation and result mapping | Approved Motion contract and joint compatibility review |
| AC-006 | 5.1 | Principal, role, permission and scope checks | Approved trusted platform identity/role interface; Core does not currently provide it |
| AC-006 | 5.2 | Resolution of an APPROVED immutable Skill release | Approved public release registry contract and authority |

**A preview tag does not freeze any PROVISIONAL section.** PROVISIONAL sections carry no compatibility promise and may change in a later revision without being treated as a stable release of that section. This draft cannot authorize its own preview tag. D-195 requires a further program decision after the package exists and before a tag is created.

Explicit exclusions:
- no runtime, SDK, registry service, identity provider, permission engine or event store;
- no manifest validator implementation or automated conformance test code;
- no Mind, Motion or Core integration claim;
- no proposal source other than a Mind result (`source.kind` is the constant `MIND`; section 4);
- no concurrent motion coordination or multi-proposal scheduler;
- no automatic rollback or assertion of reversibility;
- no physical or hardware safety validation;
- no task acceptance, milestone closure, baseline change, weight or credit.

## 11. Joint review dispositions (0.1.1-draft)

Each finding of the owner-side joint reviews (interim D-047, not independent) is dispositioned here, as KOS-SKILL-001 criteria version 2 (kritva-program D-225) requires for AC-006.

**kritva-mind#48 (Mind result to Skill proposal):**

| # | Finding | Disposition |
|---|---|---|
| 1 | Report does not keep the Mind result `status` or `created_at` | APPLIED: `mind_result_status` (required), `mind_created_at` (optional); section 4; report schema |
| 2 | `context_ref` accepted any object | APPLIED: exact `{context_id, revision}` shape; section 4; report schema |
| 3 | Absent selector and highest-match rule only in the design note | APPLIED: section 5 selection rule |
| 4 | Caret on 0.0.x and invalid ranges need fixtures | APPLIED in Skill: section 2.3 and CT-028, CT-029. The matching Mind fixtures are an upstream item |
| 5 | COMPLETED-only eligibility | NO CHANGE: compatible (stricter consumer policy, permitted by Mind) |
| 6 | Mind ordering reads as an obligation; Skill design note contradicted section 4.1 | APPLIED in Skill: section 4.1 (evaluation and reporting order only) and the design note. UPSTREAM: Mind `SEMANTICS.md` section 4 wording |
| 7 | Whole-result digest not reproducible | APPLIED: section 8.2 (RFC 8785, scope `mind-result`, encoding equivalence) |

**kritva-motion#76 (Skill to Motion commands):**

| # | Finding | Disposition |
|---|---|---|
| 1 | Identity assertion opaque until Core | NO CHANGE: stays PROVISIONAL (section 5.1); blocked on the Core security interface |
| 2 | Report lacks Motion correlation fields | APPLIED: section 7.2.1 rule 2; report schema `operationOutcome` |
| 3 | `client_request_id` derivation undefined | APPLIED: section 7.2.1 rule 1; reliance stays PROVISIONAL |
| 4 | `outcome` mixed admission and lifecycle; `UNRESOLVED` is not a Motion state | APPLIED: section 7.2.1 rule 3; `admission_result` and `motion_lifecycle_state` replace `outcome` |
| 5 | Cancellation ending in Motion FAILED | APPLIED: section 7.2.1 rule 4 |
| 6 | STOP versus CANCEL | APPLIED: section 7.2.1 rules 4 and 5 |
| 7 | Unconfirmed termination | NO CHANGE: compatible (section 7.1, `UNRESOLVED`) |
| 8 | Mind priority must not reach Motion | APPLIED: section 7.2.1 rule 6 |
| 9 | No per-step `deadline_ms` / `execution_timeout_ms` | DEFERRED: the 0.1.x manifest has no step model; section 7.2.1 rule 7 states the interim behaviour |

## 12. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-draft | 2026-12-07 | Package reviewed (REV-008) and preview-tagged `v0.1.0` (D-195, D-211) |
| 0.1.1-draft | 2026-12-09 | Joint review dispositions (section 11): Mind provenance fields and exact `context_ref`; selector edge cases and selection rule; evaluation order; Mind result digest canonicalization; draft Motion mapping rules; `operationOutcome` split into admission and lifecycle with Motion correlation fields. Every schema change is inside a part this contract marks PROVISIONAL (Mind field mapping, Motion mapping), which section 10 allows to change without a stable-release step. The `v0.1.0` preview tag is unchanged and still identifies 0.1.0-draft. |

## Upstream source evidence re-checked on 2026-12-07

The following current-main source snapshots were read for this draft. They are provenance references only; they are not approved compatibility pins.

| Upstream | Exact source snapshot | Finding relevant to this draft |
|---|---|---|
| `KritvaOS/kritva-mind` | `f7160641b1096f4eb529b4f850ff2ad2bd1c132e` | `contract/README.md` still labels the Mind 0.1.0 contract PROPOSED and not accepted; the current result schema contains the expected result/request/context/status/proposal/provenance fields. |
| `KritvaOS/kritva-motion` | `5fd4d15c38e2b926325b7f972415c7eb851c5001` | `contract/MOTION_CONTRACT.md` remains DRAFT revision 6; `motion-command.schema.json` describes `identity_assertion` as PROVISIONAL. |
| `KritvaOS/kritva-core` | `42253f9d9a81dd0823d383895d3c3f34d9a236bd` | Core security documents explicitly state that Core does not authenticate entities and does not provide an authorization boundary. |

These findings are why the Core/platform identity, Mind compatibility, Motion mapping, capability vocabulary, precondition semantics and release registry sections remain PROVISIONAL. No integration or approval is inferred from reading an upstream main branch.

## References

- [ACCEPTANCE_CRITERIA.md](../ACCEPTANCE_CRITERIA.md) — Owner-approved AC-001..AC-006 (D-209); M1 preview package conditions in section 3B (D-195).
- [ADR-001 to ADR-008](../docs/architecture/README.md) — repository-adopted PROPOSED architecture decisions.
- [DEPENDENCY_REGISTER.md](../docs/architecture/DEPENDENCY_REGISTER.md) — current upstream interface states.
- [MIND_SKILL_INTERFACE.md](../docs/design/MIND_SKILL_INTERFACE.md) — proposed Mind-to-Skill design input.
