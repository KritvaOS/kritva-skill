# V2-M1-SKILL-001 — Preview Package Completion Record

**Record status:** MERGED — evidence record for the D-195 Skill preview path; effective as a merged record, not as task acceptance or completion  
**Task:** `KOS-SKILL-001`  
**Milestone:** `V2-M1` — Studio  
**Preview package:** Skill contract `0.1.0-draft`  
**Record date:** 2026-12-07
**Later status (note added 2026-12-19):** after this record, the owner approved criteria version 2 for `KOS-SKILL-001` (kritva-program D-225, 2026-12-09) and accepted the task under them (D-226, 2026-12-09; kritva-program approval A911). Where this record says the task remains `IN_PROGRESS`, it describes the state on its record date.

## 1. Purpose and status boundary

This record captures the specification-package evidence required by kritva-program decision D-195 for the M1-specific interpretation of “Skill contract reviewed and tagged v0.1.0”. It is a package-preview record, not a task-completion record.

**`KOS-SKILL-001` remains `IN_PROGRESS`.** The Owner-approved functional criteria AC-001 through AC-006 (D-209) are criteria approval only. Neither this record nor the package merges, Owner package review, D-211, or a later preview tag accepts or completes the task, awards credit, approves a runtime, releases Skill as a dependency, or closes V2-M1.

This record does not authorize runtime, manifest-validator, or conformance-test implementation. It does not freeze any PROVISIONAL contract section or claim executable Mind/Motion integration, an approved security-authority integration, hardware validation, or safety validation.

## 2. Preview deliverable and immutable source evidence

The deliverable is the merged specification package in `KritvaOS/kritva-skill`:

| Artifact | Purpose |
|---|---|
| `contract/SKILL_CONTRACT.md` | Draft Skill contract |
| `contract/manifest.schema.json` | JSON Schema Draft 2020-12 manifest schema |
| `contract/execution-report.schema.json` | JSON Schema Draft 2020-12 execution-report schema |
| `contract/ERROR_CODES.md` | Draft error/reason-code registry |
| `contract/CONFORMANCE_TEST_PLAN.md` | Planned conformance cases mapped to AC-001..AC-006 |

Source history:

- PR [#36](https://github.com/KritvaOS/kritva-skill/pull/36) merged the initial specification package at `e6ec33f33cc6da1542c6a6ae67ebaa12f7b94e53`.
- PR [#37](https://github.com/KritvaOS/kritva-skill/pull/37) merged package-integrity corrections at `1608385158ae478b43ed080280bffb5f4ff7e97a`. This is the corrected package commit and the only permitted target for the D-195 preview tag under D-211.
- PR #37 removed seven accidental duplicate documents from `contract/`, corrected AC-006 coverage to CT-020..CT-027 (the plan contains CT-001..CT-027), corrected the execution-report version-selector regular expression, and added `contract/reviews/REV-008-OWNER-PACKAGE-REVIEW.md`.

The Owner review record REV-008 documents the Owner's explicit approval of the merged package in the interim D-047 review role and expressly says the review is **not independent**. REV-008 identifies the initial package commit `e6ec33f...` as its reviewed package commit and describes the later integrity corrections. This record preserves that chronology; it does not relabel REV-008 as an independent review or claim that its reviewed-commit field was rewritten to PR #37's merge commit.

## 3. Governance approvals and decisions

- **D-209** (kritva-program PR #257, merged): Owner-approved functional acceptance criteria AC-001 through AC-006 exactly as recorded in the reviewed `ACCEPTANCE_CRITERIA.md` revision. This is not task acceptance, completion, credit, or release.
- **REV-008** (merged in Skill PR #37): Owner package review under the interim D-047 role; not independent review.
- **D-211** (kritva-program PR #259, merged at `f1c5daabf0b82e7bab50c5d40d2190c2072f0656`): corrects D-210's sequencing defect and approves the post-package M1 preview interpretation. It supersedes D-210's earlier tag-target clause and requires any later Skill preview tag to target the corrected PR #37 merge commit `1608385158ae478b43ed080280bffb5f4ff7e97a`.

D-210 (PR #258) merged before PR #37 and did not meet its own stated sequencing precondition. D-211 is the effective post-package decision for this preview path.

## 4. Required CI evidence

### PR #37 corrected head

All five required PR workflows succeeded on head commit `0f6a0b7d6573485050a53ab1a27b2a70f8ae61b4`:

| Workflow | Run ID | Result |
|---|---:|---|
| secret-scan | 47834105286 | SUCCESS |
| commit-message-check | 47834105267 | SUCCESS |
| readme-check | 47834105268 | SUCCESS |
| progress-check | 47834105298 | SUCCESS |
| pr-acceptance-gate | 47834105317 | SUCCESS |

### PR #37 merge commit

Post-merge push workflows succeeded on corrected package merge commit `1608385158ae478b43ed080280bffb5f4ff7e97a`:

| Workflow | Run ID | Result |
|---|---:|---|
| secret-scan | 47834216870 | SUCCESS |
| readme-check | 47834216999 | SUCCESS |
| progress-check | 47834216929 | SUCCESS |

The commit-message and PR-acceptance workflows are PR-event checks and are evidenced above on the exact PR head; they are not represented as push runs on the merge commit.

### Test-gate disposition

- `make test-unit`: `NOT_IMPLEMENTED`
- `make test-integration`: `NOT_IMPLEMENTED`
- `make test-regression`: `NOT_IMPLEMENTED`

These gates remain NOT_IMPLEMENTED until the separately planned KOS-SKILL-002 implementation work. They are not passes and no test execution is claimed. The conformance test plan is planned evidence only, not executed conformance evidence. No hardware-in-loop or physical/safety validation is claimed.

## 5. D-195 section 3B disposition

| D-195 condition | Evidence / disposition |
|---|---|
| 1. Merged specification package; no runtime; implementation gates remain NOT_IMPLEMENTED | **SATISFIED** by the five artifacts listed in section 2 and the gate disposition in section 4 |
| 2. Every section 3A part marked PROVISIONAL in the contract; preview tag does not freeze it | **SATISFIED** in `contract/SKILL_CONTRACT.md`; no PROVISIONAL section is frozen by this preview |
| 3. Owner package review under interim D-047 role, recorded as not independent | **RECORDED** by REV-008; review chronology and reviewed commit are preserved in section 2 |
| 4. Program decision approving preview interpretation after package exists | **SATISFIED** by D-211, merged after PR #37 |
| 5. Annotated `v0.1.0` preview tag on corrected merge commit, after merge and green required checks | **SATISFIED** by Owner-supplied remote tag evidence: annotated tag object `3d84269ca17bb479c6fb6443a804900ee9db63cd`, peeled target `1608385158ae478b43ed080280bffb5f4ff7e97a`; the tag annotation identifies this completion record, the target commit, required check evidence and D-211, and states that it is a preview of a draft contract |
| 6. Completion record states evidence, deferred work and approvals | **SATISFIED** by this merged completion record (PR #38) |

The preview tag must be annotated, target `1608385158ae478b43ed080280bffb5f4ff7e97a`, and its message must identify this completion record, the target commit, the required check evidence and D-211, and explicitly say that it is a preview of a draft contract. Do not create the tag before this record is merged.

## 6. Deferred and PROVISIONAL work

The following section 3A matters remain explicitly PROVISIONAL and carry no compatibility promise. A preview tag does not freeze them.

| Criterion | Deferred / PROVISIONAL matter | Required upstream input |
|---|---|---|
| AC-001 | Capability identifiers and manifest permission mapping | Approved capability vocabulary/catalogue (ADR-003) |
| AC-002 | Trusted state source, freshness limits and precondition re-evaluation triggers | Trusted state interface and approved precondition vocabulary (ADR-004) |
| AC-005 | Motion command, query and cancellation mapping | Approved Motion contract; Motion section 16 remains PROVISIONAL (ADR-007) |
| AC-006 | Principal identity, role and permission checks; approved release resolution | Core security interface (currently UNDEFINED) and approved release registry (ADR-001/ADR-002) |

Additional deferred work and limitations:

- No runtime, service, manifest validator, or automated contract-test implementation exists.
- Unit, integration and regression gates remain NOT_IMPLEMENTED.
- The conformance test plan is not executed test evidence.
- Mind and Motion remain draft upstream dependencies; their current references are not approved compatibility pins.
- Core does not currently provide an authenticated identity/role interface. No Core API or authorization service is inferred or invented.
- Upstream contract-owner review and resolution of the PROVISIONAL interfaces remain outstanding.
- No executable Mind or Motion integration, approved security-authority integration, hardware-in-loop validation, or physical/safety validation is demonstrated.
- Any implementation work belongs to separately authorized future work; this record does not pull M2 implementation gates into M1.

## 7. Task, credit, release and milestone disposition

| Item | State after this record |
|---|---|
| `KOS-SKILL-001` | **IN_PROGRESS** |
| AC-001..AC-006 criteria approval | Owner-approved by D-209; not task acceptance |
| Specification package | Merged, draft `0.1.0-draft` |
| Owner package review | Recorded in REV-008; interim D-047 role, not independent |
| Preview interpretation | Approved by D-211 |
| Skill preview tag `v0.1.0` | Annotated tag created; tag object `3d84269ca17bb479c6fb6443a804900ee9db63cd`, peeled target `1608385158ae478b43ed080280bffb5f4ff7e97a`; remote `ls-remote` verification supplied by Owner |
| Task acceptance / completion | Not granted |
| Task credit | No credit awarded by this record |
| V2-M1 milestone | Remains open; this Skill-specific record does not close the program milestone |

The final V2-M1 exit review remains governed by the program's formal exit conditions and D-209, including Core, Sense, Mind, Motion and Skill verification, DEP-001 evidence, and the Studio ownership-location decision. This Skill-specific record is not the global V2-M1 completion record.

## 8. Evidence index

- Skill PR #36: https://github.com/KritvaOS/kritva-skill/pull/36
- Skill PR #37: https://github.com/KritvaOS/kritva-skill/pull/37
- Corrected package commit: https://github.com/KritvaOS/kritva-skill/commit/1608385158ae478b43ed080280bffb5f4ff7e97a
- Owner package review: `contract/reviews/REV-008-OWNER-PACKAGE-REVIEW.md`
- Approved criteria: `ACCEPTANCE_CRITERIA.md` sections 3A and 3B; D-209
- Preview decision: kritva-program D-211, merge commit `f1c5daabf0b82e7bab50c5d40d2190c2072f0656`
- Annotated preview tag evidence: Owner-supplied remote `ls-remote` verification; tag object `3d84269ca17bb479c6fb6443a804900ee9db63cd`, peeled target `1608385158ae478b43ed080280bffb5f4ff7e97a`
- Program evidence record: kritva-program PR #260, merge commit `632eb8dad57b0547f47de15031bdcc9048595918`
- PR #37 required workflow run IDs and outcomes: section 4
- Program preview definition: kritva-program D-195

---

**Approval boundary:** This record documents evidence and status only. Its merge must not be interpreted as task acceptance, task completion, credit, release, or V2-M1 closure. The annotated preview tag is a separate subsequent action and must follow the exact target and message requirements above.
