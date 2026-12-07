# Skill Error and Reason Codes 0.1.0-draft

**Task:** KOS-SKILL-001  
**Status:** PROPOSED candidate registry; not approved or released  
**Contract:** [SKILL_CONTRACT.md](SKILL_CONTRACT.md)  
**Schema:** [execution-report.schema.json](execution-report.schema.json)

This draft establishes one Skill-specific namespace for proposal disposition reasons, execution failures and report errors. The names below include the initial proposals in `MIND_SKILL_INTERFACE.md` plus additional draft candidates needed to cover manifest, downstream-operation, cancellation and resource-reporting failures. D-209 approved AC-001..AC-006, not this code list. Every code and meaning remains a proposal until it receives the required review and approval.

## 1. Codes

| Code | Meaning | Required behavior |
|---|---|---|
| `SKILL_MANIFEST_INVALID` | The manifest is malformed or does not validate against the declared contract schema. | No proposal is cleared; reject the manifest. |
| `SKILL_RESULT_MALFORMED` | The Mind result or an individual proposal is malformed, contains unknown fields, or violates a required semantic rule. | Decline the affected proposal; no dispatch. |
| `SKILL_CONTRACT_INCOMPATIBLE` | The Mind result's contract version is outside the Skill consumer's supported range. | Decline the affected proposal; no dispatch. |
| `SKILL_RESULT_STATUS` | The enclosing Mind result is not COMPLETED under the initial Skill eligibility policy. | Decline every proposal in that result; no dispatch. |
| `SKILL_UNRESOLVED` | The requested Skill identity cannot be resolved in the Skill's declared release inventory. | Decline the proposal; no dispatch. |
| `SKILL_VERSION_UNAVAILABLE` | No eligible immutable release matching the selector is available with an approval state of APPROVED. | Decline the proposal; no dispatch. |
| `SKILL_CAPABILITY_UNAVAILABLE` | A required capability is absent, unknown, unapproved or cannot be invoked through a declared interface. | Decline or fail the operation before dispatch; report exact stage. |
| `SKILL_PARAMETERS_INVALID` | The invocation parameters fail validation against the resolved manifest input schema. | Decline the proposal; no dispatch. |
| `SKILL_PRECONDITION_UNMET` | A required precondition is NOT_SATISFIED, or remains UNKNOWN for a reason other than a separately identified stale-input condition. | Block progression; do not dispatch. |
| `SKILL_INPUT_STALE` | Required input or trusted state is stale, from an invalid clock comparison, or outside an approved freshness bound. | Block progression or further dispatch; do not treat stale data as satisfied. |
| `SKILL_NOT_AUTHORIZED` | The caller lacks a required permission, or identity/role/permission authority is missing, denied, stale or cannot be verified. | Fail closed; do not dispatch new operations. |
| `SKILL_OPERATION_REJECTED` | A declared downstream capability interface rejected an operation at admission. | Stop subsequent dispatch; record the downstream result without equating admission with execution. |
| `SKILL_OPERATION_FAILED` | A dispatched downstream operation or Skill step reached a failed outcome. | Stop subsequent dispatch; record completed, failed and undispatched steps. |
| `SKILL_CANCELLATION_UNCONFIRMED` | The required cancellation or safe-terminal outcome could not be confirmed. | Lifecycle MUST be FAILED, termination_status MUST be UNRESOLVED; never report CANCELLED. |
| `SKILL_RESOURCE_LIMIT_EXCEEDED` | A declared resource limit was exceeded or could not be satisfied under the applicable policy. | Record the limit, value, unit and evidence classification; do not fabricate a measurement. |
| `SKILL_INTERNAL_ERROR` | An otherwise unclassified Skill-internal failure occurred. | Fail closed for new dispatch and preserve the available evidence. |

## 2. Disposition use

The following codes are intended to explain a `DECLINED` proposal:

- `SKILL_RESULT_MALFORMED`
- `SKILL_CONTRACT_INCOMPATIBLE`
- `SKILL_RESULT_STATUS`
- `SKILL_UNRESOLVED`
- `SKILL_VERSION_UNAVAILABLE`
- `SKILL_CAPABILITY_UNAVAILABLE`
- `SKILL_PARAMETERS_INVALID`
- `SKILL_PRECONDITION_UNMET`
- `SKILL_INPUT_STALE`
- `SKILL_NOT_AUTHORIZED`

A `DECLINED` proposal dispatches no Motion command. A `CLEARED` disposition is not a Motion admission or execution result. An error after a CLEARED disposition is recorded in the execution report and does not rewrite the historical disposition.

## 3. Severity and reporting

- `ERROR` is used for an outcome that blocks the requested execution or makes its result unsuccessful.
- `WARNING` may be used only for a non-blocking condition that does not change eligibility or lifecycle. A warning MUST NOT disguise an unknown authorization or precondition outcome.
- Every error record carries `code`, `severity`, and a human-readable `message`. Structured `detail` MAY carry safe, non-secret diagnostic facts.
- Consumers MUST branch on the stable `code`, not on `message`.
- Error records MUST NOT contain credentials, bearer tokens, secrets or unnecessary personal data.
- Retryability is intentionally not defined by this draft. A code does not by itself mean that retry is safe.

## 4. Lifecycle invariants

- A declined proposal has no execution and dispatches nothing.
- Failure of the start-time authorization or release check produces `LOADED -> FAILED` and `termination_status=NOT_REQUESTED`.
- `CANCELLED` is permitted only when the required stopped or safe-terminal outcome is confirmed.
- An unconfirmed termination MUST be represented as `FAILED` with `termination_status=UNRESOLVED`.
- Missing resource telemetry MUST NOT be represented as a measured zero.
- An error code does not replace the detailed downstream Motion error code; downstream codes are preserved in structured detail/reference fields where allowed by the approved interface.

## 5. Change control

Codes are stable identifiers. Reusing a code with a different meaning is prohibited. Adding a code or changing a code's semantics requires a contract change, changelog entry, compatibility review and an approved decision. The code list is still PROPOSED in this draft; no runtime may assume it is a released error registry.
