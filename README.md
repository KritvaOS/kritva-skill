# kritva-skill

> Planning and governance repository for the Skill manifest and execution contract of the Kritva OS V2 plan. There is no implementation yet: the repository holds acceptance criteria, planning records, pull-request checks and rules, and no source code. The visibility class of this repository is PUBLIC (D-063).

| Property | Value |
|---|---|
| Project | KritvaOS (Kritva OS V2) |
| Repository | `KritvaOS/kritva-skill` |
| Repository Type | Capability (contract only; planning baseline, no implementation) |
| Visibility Class | PUBLIC (owner decision D-063 in kritva-program; it is an exception to the D-039 recommendation of PRIVATE, and no release review is recorded) |
| GitHub Setting | PUBLIC, the same as the class (D-063 in kritva-program keeps this repository public and takes it out of the return-to-private plan); OWNER-ATTESTED: no independent check of the setting and no verification date is recorded here |
| Lifecycle Status | PLANNING (governance baseline only) |
| Repository Owner | Project owner (role; see section 15) |
| Security Owner | Security Owner role ([SECURITY.md](SECURITY.md)) |
| Architecture | proposed architecture decisions; repository-adopted as PROPOSED ([docs/architecture/](docs/architecture/)) |
| Contract Specification | PROPOSED 0.1.1-draft; not approved or released ([contract/](contract/)); the annotated pre-release tag `v0.1.1-draft` identifies 0.1.1-draft and the `v0.1.0` preview tag identifies 0.1.0-draft |
| Milestones | [planning/MILESTONE.md](planning/MILESTONE.md) and [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) |
| Tasks | [planning/TASKS.md](planning/TASKS.md) |
| Acceptance Criteria | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) |
| Status Reporting | [status/status.json](status/status.json) (schema 2.0) and the generated progress view [status/STATUS.md](status/STATUS.md) (see section 10) |
| License | [LICENSE](LICENSE) (Apache License 2.0; see section 17 for an open question) |

This README follows the Kritva README standard ([`common/readme/README_STANDARD.md`](https://github.com/KritvaOS/kritva-standard/blob/main/common/readme/README_STANDARD.md) in [kritva-standard](https://github.com/KritvaOS/kritva-standard)). It is a navigation map; the documents it links own the detail.

## 1. Purpose and Scope

Kritva Skill is the part of Kritva OS V2 that will own the Skill manifest and execution contract. This repository now contains a PROPOSED contract specification draft; it still has no runtime implementation.

**This repository owns** (as planned): the Skill manifest and execution contract: skill identity and version, declared capabilities, input and output schema, preconditions, lifecycle, resource and failure reporting.

**This repository does not own**: capability implementations (kritva-sense, -motion, -mind), the control plane (kritva-raas), and the platform foundation (kritva-core).

**Implementation state.** IMPLEMENTED: governance baseline and repository checks. ARCHITECTURE: eight PROPOSED ADRs, repository-adopted through pull request #25, are consolidated under [docs/architecture/](docs/architecture/). SPECIFICATION: a draft 0.1.0 package now exists under [contract/](contract/), including manifest and execution-report schemas, error-code candidates and a conformance test plan; it is PROPOSED, not approved or released. NOT IMPLEMENTED: runtime, validator, source code, conformance test (CT) implementation (only schema fixture tests and a two-rule semantic check exist, under `tests/contract/` and `scripts/contract/`), unit/integration/regression gates and release. KOS-SKILL-001 is COMPLETE and accepted by the program (owner acceptance 2026-12-09, kritva-program D-226, approval A911) under criteria version 2 (D-225), on specification-level evidence; AC-001..AC-006 are Owner-approved under D-209. Acceptance of the task is not a runtime, a release or contract approval. Source folders are added only when a real task needs them, so their absence is intended and is not a defect.

## 2. Position in the KritvaOS Ecosystem

Kritva Skill is one of the capability repositories planned for Kritva OS V2, next to the other capability repositories and above the platform foundation (kritva-core). It is planned and tracked from [kritva-program](https://github.com/KritvaOS/kritva-program). The roster, order and dependencies of repositories are owned by kritva-program (`v2/planning/repo-pipeline.json`), not by this README. Boundaries: capability implementations (kritva-sense, -motion, -mind), the control plane (kritva-raas), and the platform foundation (kritva-core).

## 3. Architecture

The proposed architecture package is under [docs/architecture/](docs/architecture/). It records eight ADRs, repository-adopted as PROPOSED through pull request #25. The draft specification package is under [contract/](contract/); it is not an approved or released interface. AC-001..AC-006 are Owner-approved under D-209; KOS-SKILL-001 is accepted under criteria version 2 (D-225, D-226). Upstream compatibility approvals, runtime implementation and conformance test implementation remain outstanding. Interfaces are contract-first and versioned independently of program phases ([AGENTS.md](AGENTS.md)). Manifest conformance is a software property and does not show that an executed Skill is safe on a robot.

## 4. Documents to Read First

Role first, then the status the document declares. A label is a role, not an approval; where a document does not declare a status in its header, none is shown here.

| # | Document | Label, status | What it answers |
|---|---|---|---|
| 1 | [AGENTS.md](AGENTS.md) | AUTHORITATIVE for the rules for agents and contributors in this repository; in force | Scope, boundaries, commits, tests, tags |
| 2 | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | AUTHORITATIVE; AC-001..AC-006 Owner-approved under D-209; task acceptance/weight/credit remain separate | What the first task must satisfy |
| 3 | [docs/architecture/README.md](docs/architecture/README.md) | PROPOSED architecture consolidation package; repository-adopted | Architecture decisions and dependencies |
| 4 | [contract/README.md](contract/README.md) | PROPOSED 0.1.1-draft specification package; not approved or released | Draft contract document, schemas, error codes and conformance plan |
| 5 | [planning/TASKS.md](planning/TASKS.md) | AUTHORITATIVE for this repository's task inventory (proposed registry, PD-004) | Which tasks exist and their status |
| 6 | [planning/MILESTONE.md](planning/MILESTONE.md) | POINTER: milestone dates live only in kritva-program `v2/planning/milestones.json` | Where the schedule is |
| 7 | [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) | REFERENCE: historical snapshot of the repository's own record, as of the governance baseline commit; not a schedule | Milestone status and evidence |
| 8 | [planning/REVIEW_CHECKLIST.md](planning/REVIEW_CHECKLIST.md) | AUTHORITATIVE for the pull-request review list | What a reviewer checks |
| 9 | [planning/GIT_COMMIT_STEP.md](planning/GIT_COMMIT_STEP.md) | REFERENCE | How to branch, commit, check, merge and tag |
| 10 | [planning/CHANGELOG.md](planning/CHANGELOG.md) | REFERENCE | What changed |
| 11 | [CONTRIBUTING.md](CONTRIBUTING.md) | AUTHORITATIVE for contribution steps | How to contribute |
| 12 | [SECURITY.md](SECURITY.md) | AUTHORITATIVE for vulnerability reporting (route tested 18 October 2026, owner-attested) | How to report a vulnerability |

## 5. Repository Structure and File Responsibilities

Labels: INPUT is edited by hand and read by a tool or review; GENERATED is written by a tool and never edited; EVIDENCE supports a claim; AUTHORITATIVE owns a rule; REFERENCE governs nothing. A label is a role, not an approval.

| Path | Content | Label, status | Notes |
|---|---|---|---|
| [planning/](planning/) | Tasks, milestones, milestone status, review checklist, commit step, changelog | MIXED: planning records | Governs execution and acceptance |
| [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | Criteria and test gates for KOS-SKILL-001 | AUTHORITATIVE; AC-001..AC-006 approved under D-209 | Accepted criteria are never edited; a change is a new version |
| [scripts/](scripts/) | `docs_check.py` (link check), `pipeline/pr_gate.py` (PR gate), `security/` (commit checkers), `check_readme.py` (README check), `check_action_pins.py` (every workflow `uses:` pinned to a commit SHA), `contract/semantic_check.py` (two contract rules JSON Schema cannot express) | INPUT; IMPLEMENTED | `pipeline/` and `security/` are protected paths of the gate |
| [tests/](tests/) | `commit_message_check/` (commit checker tests), `readme_check/` (README checker tests), `action_pin_check/` (action pin checker tests) and `contract/` (schema fixture tests) | EVIDENCE; IMPLEMENTED | `contract/` checks the two schemas and `scripts/contract/semantic_check.py` against fixtures with jsonschema (`python3 -m unittest discover -s tests/contract`, run by the `contract-tests` workflow); it executes no CT case of the conformance test plan in full |
| [.github/](.github/) | CODEOWNERS, pull request template, `kritva-gate.json` and six workflows | AUTHORITATIVE | `kritva-gate.json` configures the PR gate |
| [Makefile](Makefile) | Check targets; unimplemented gates exit 3 | INPUT; IMPLEMENTED | See section 11 |
| [docs/architecture/](docs/architecture/) | Architecture overview, eight ADRs and upstream dependency register | PROPOSED; repository-adopted | Architecture baseline candidate |
| [contract/](contract/) | Draft contract, manifest/report schemas, error-code candidates and conformance test plan | PROPOSED 0.1.1-draft; not approved or released | Specification artifacts only; no runtime or test implementation |
| [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [LICENSE](LICENSE) | Rules, contribution steps, security policy, licence | AUTHORITATIVE | |
| `src/`, `include/`, `status/`, `examples/` | Source, interfaces, status report, examples | NOT YET IMPLEMENTED (absent) | Added only when a real task needs them |

## 6. Toolchain and Development Workflow

| Tool | Purpose | Version | Check |
|---|---|---|---|
| Python 3 | Check scripts, PR gate, tests (standard library only) | 3.12.16 in CI; the scripts use only the standard library | `python3 --version` |
| GNU make | Convenience wrapper | any | `make --version` |
| Git | Branching and the commit checker | any | `git --version` |

There is no build, compiler or package toolchain because there is no implementation. Work follows [planning/GIT_COMMIT_STEP.md](planning/GIT_COMMIT_STEP.md): branch from an up-to-date `main`, commit with the format in section 12, run the checks, open a pull request.

```bash
make check          # check: required planning files exist; commit-message checker tests pass
make docs-check     # check: every relative Markdown link points to an existing file
make check-readme   # check: structural check of this README only
```

## 7. Dependencies and Interfaces

| Dependency | Direction | Kind | Contract | State |
|---|---|---|---|---|
| kritva-core | upstream | planned contract use; no Git submodule, build or runtime link | trusted identity/role interface | UNDEFINED: no approved contract version or immutable reference is pinned |
| kritva-mind | upstream | planned contract use; no Git submodule, build or runtime link | versioned Mind result/proposal contract | DRAFT: `0.1.0-draft`, source snapshot checked 2026-12-07 at `f7160641b1096f4eb529b4f850ff2ad2bd1c132e`; not approved or normative |
| kritva-motion | upstream | planned contract use; no Git submodule, build or runtime link | versioned Motion command/lifecycle contract | DRAFT revision 6, source snapshot checked 2026-12-07 at `5fd4d15c38e2b926325b7f972415c7eb851c5001`; not approved or normative |
| public platform integration boundary | peer interface | contract-only; no private implementation dependency | public platform integration API | UNDEFINED: no approved public interface contract is established |

The Mind and Motion source SHAs above are audit snapshots only; both contracts remain DRAFT and are not approved runtime dependencies. Core security documentation was re-read at `42253f9d9a81dd0823d383895d3c3f34d9a236bd` on 2026-12-07 and explicitly states that Core does not authenticate entities or provide authorization. Identity/roles, public platform integration, registry, capability vocabulary and precondition interfaces remain UNDEFINED. Per-dispatch identity and registry checks make those services runtime availability dependencies; freshness, cache and timeout policy remain open in [DEPENDENCY_REGISTER.md](docs/architecture/DEPENDENCY_REGISTER.md). Five kinds of relationship are kept apart: program ordering, Git submodule, source or build dependency, runtime integration, and governance or status reporting. A PLANNED dependency is not an integration that exists.

## 8. Milestones and Implementation Plan

Proposed milestone outcomes below; the dates live only in kritva-program `v2/planning/milestones.json` (see the pointer in [planning/MILESTONE.md](planning/MILESTONE.md)), and the status recorded in [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md) is a historical snapshot:

| ID | Program milestone | Status recorded here | Outcome (proposed) |
|---|---|---|---|
| V2-M0-SKILL-001 | V2-M0 FOUNDATION | BASELINE MERGED, NOT CLOSED (KOS-SKILL-M0-001 accepted, kritva-program approval A892; see [planning/MILESTONE_STATUS.md](planning/MILESTONE_STATUS.md)) | Repository governance baseline merged: acceptance criteria, CI checks, CODEOWNERS, AGENTS.md. |
| V2-M1-SKILL-001 | V2-M1 STUDIO | PROPOSED | Architecture baseline and PROPOSED 0.1.0-draft contract package (schemas and plan exist; no runtime, validation implementation or M1 closure). |
| PROPOSED-NEW-SKILL-002 | V2-M2 BUILD & ARTIFACT | PROPOSED programme work item | Build and package. |
| PROPOSED-NEW-SKILL-003 | V2-M3 CONTROL PLANE | PROPOSED programme work item | Control Plane registration through an approved public interface. |
| PROPOSED-NEW-SKILL-004 | V2-M5 EXECUTION | PROPOSED programme work item | Runtime against simulated capabilities; resolve multi-proposal scheduling. |
| PROPOSED-NEW-SKILL-005 | V2-M8 PRODUCTION | PROPOSED programme work item | Production readiness. |

The dates are in kritva-program `v2/planning/milestones.json` only, reached through the pointer in [planning/MILESTONE.md](planning/MILESTONE.md); this repository does not copy them. Planning dates are not delivery commitments. D-159 withdrew confidence in the previous V2-M1 target and D-160 (PD-022) later approved a replacement schedule. The package includes a draft specification; upstream compatibility approvals and implementation remain outstanding. No M1 progress or completion is claimed. The status table is "as of the governance baseline commit" and may lag the repository (it shows the governance baseline as IN_REVIEW although the baseline change has since been merged). A milestone closes only through an approved `COMPLETION_RECORD.md`; a tag or a merge does not close it, and no completion record exists.

## 9. Tasks and Acceptance Criteria

- **Where tasks live.** [planning/TASKS.md](planning/TASKS.md) lists the tasks (registry type `repo-tasks-md`, prefix `KOS-SKILL`); the proposed task registry is program decision PD-004. Tasks are planning inventory with no weight and no credit until a separately approved baseline amendment. The v12 snapshot's `PROPOSED-NEW-SKILL-002` through `PROPOSED-NEW-SKILL-005` are programme planning work items only; do not add them to `planning/TASKS.md`. Any ID, scope, weight or milestone change requires a kritva-program baseline amendment.
- **Acceptance.** [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) holds the criteria and test gates; AC-001..AC-006 are Owner-approved under D-209. For KOS-SKILL-001, criteria version 2 ([tasks/KOS-SKILL-001/ACCEPTANCE_CRITERIA_v2.md](tasks/KOS-SKILL-001/ACCEPTANCE_CRITERIA_v2.md)) is approved by kritva-program D-225; its header still reads PROPOSED because the approved file is kept byte for byte, and D-225 is the approval record. Criteria approval is not task acceptance or credit. Unimplemented gates are reported as NOT_IMPLEMENTED and are never counted as a pass. [planning/REVIEW_CHECKLIST.md](planning/REVIEW_CHECKLIST.md) is the review list.
- Work is not accepted because a commit or merged pull request exists, a check is green or a milestone says it is proposed. Interface and boundary changes, safety and security behaviour and dependency changes need human review ([AGENTS.md](AGENTS.md)).

## 10. Status Reporting and Program Integration

**Progress view.** [status/STATUS.md](status/STATUS.md) is a generated progress view: a bar of accepted weight, with execution, evidence, acceptance and release readiness kept apart. `scripts/progress_report.py` renders it from the pinned snapshot `status/program_snapshot.json`, which kritva-program writes (`tools/publish_repo_progress.py`, decision D-120). The `progress-check` workflow runs on pull requests and on pushes to main, runs `python3 scripts/progress_report.py --check` (read-only), and fails when the report and the snapshot differ or when the snapshot is more than 60 days old (kritva-program D-165). The view is a derived snapshot of the program and can lag it; it records no acceptance, and its figures are not repeated in this README (README standard, rule 4).

A `status/` directory holds `status/status.json` (schema 2.0), which reports facts only; this repository has no generator for it. The program tracks its tasks through the registry named in `.github/kritva-gate.json` (`planning/TASKS.md`, type `repo-tasks-md`). This repository reports facts only and earns no program credit; nothing in it adds baseline weight (kritva-program decides baseline, weights, approvals and gates).

| Dimension | Source record | Authority |
|---|---|---|
| Execution | the task status in [planning/TASKS.md](planning/TASKS.md); KOS-SKILL-001 is ACCEPTED (D-226; credited by kritva-program, approval A911) | The task owner records it |
| Evidence | none recorded: no CI run, test result or review record is cited as task evidence | Evidence is recorded at acceptance, by the author, and checked by another reviewer |
| Acceptance | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), the review record and the central approvals in kritva-program | The independent reviewer and the owner, never a status report |
| Release readiness | not defined: no release or completion record exists; the `v0.1.0` and `v0.1.1-draft` tags mark contract drafts, not releases | The owner, through the central gates |

## 11. Build, Test, Regression and Validation

CI runs six workflows; `progress-check` is described in section 10. `make check` is a local command and is not the same as CI.

| Workflow | Trigger | What it runs |
|---|---|---|
| `commit-message-check` | pull requests | the commit checker's unit tests, and the checker on the pull request's commits (rejects AI-session trailers and links only); then the conflict-marker checker's tests, and `scripts/check_conflict_markers.py` on the files the pull request adds, modifies or renames (fails on `<<<<<<< `, `>>>>>>> ` and a `=======` between them); then the action pin checker's tests, and `scripts/check_action_pins.py` (fails when a `uses:` reference in `.github/` or an `action.yml` is not pinned to a full commit SHA with a version comment) |
| `pr-acceptance-gate` | pull requests | `scripts/pipeline/pr_gate.py static` against `.github/kritva-gate.json`: report-only rules R01 commit format, R02 task exists and is open, R03 acceptance criteria changed, R04 protected paths, R05 completion record, R06 required workflows, R07 required approvals, R08 dependencies. REJECT fails the check; NEEDS_HUMAN and APPROVE pass it; it posts or updates a report comment and approves and merges nothing |
| `readme-check` | pull requests; push to `main` | the README checker's unit tests, then `python3 scripts/check_readme.py README.md` (structure, metadata and local links only; not a required check yet, D-067) |
| `secret-scan` | push to `main`; pull requests; manual dispatch | gitleaks over the git history |
| `contract-tests` | pull requests; push to `main` | installs jsonschema from `tests/contract/requirements.txt` (hashes pinned), runs `python3 -m unittest discover -s tests/contract` (valid fixtures pass, invalid fixtures are rejected for their stated reason) and lists CT-001..CT-035 with or without fixtures in the job summary; not a required check |

| Command | Effect | Notes |
|---|---|---|
| `make check` | check | required planning files exist; the commit-message checker's unit tests run; it does not run `docs-check`, the PR gate or any contract test |
| `make docs-check` | check | every relative Markdown link points to an existing file (not an anchor check) |
| `make check-readme` | check | structural check of this README only (metadata, topics, relative links, placeholders); a PASS does not show the content is accurate; not part of `make check` or CI |
| `make preflight` | check | the CI checks run locally: `make check`, `make docs-check`, `make check-readme` and the README checker tests, `make progress-check`, the commit checks and the static PR gate over your branch commits, and no test target (the test targets are NOT_IMPLEMENTED and are left out, never counted as a pass); lists every failure; run `git fetch origin` first; it does not run `secret-scan` and does not replace CI |
| `make hooks-install`, `make preflight-hook-off` | modify | `hooks-install` makes `git push` run `make preflight` in this clone; `preflight-hook-off` turns that off (`git push --no-verify` skips it once) |
| `make lint`, `make test-unit`, `make test-integration`, `make test-regression`, `make test`, `make acceptance` | placeholder | print NOT_IMPLEMENTED and exit 3: they check nothing and are never a pass |
| `python3 scripts/security/check_commit_format.py --range origin/main..HEAD` | check | the commit format of the commits on a branch (the PR gate runs the same check as rule R01) |

The contract specification draft exists under `contract/`, but there is no runtime, validator or conformance test implementation; `tests/contract/` holds schema fixture tests, and `scripts/contract/semantic_check.py` checks two semantic rules only. A passing `make check` shows only that the listed files exist and that the commit checker's own tests pass. It does not show that a design is right, that a gate is closed or that anything is safe. `.github/kritva-gate.json` declares three required checks (`secret-scan`, `commit-message-check` and `pr-acceptance-gate`); that list is the gate's own declaration, not the branch ruleset. [AGENTS.md](AGENTS.md) and [CONTRIBUTING.md](CONTRIBUTING.md) now name the same three. The owner decided that `pr-acceptance-gate` is a required check in the `main` ruleset (PD-018, D-061); the owner states that it has been added to the `main` ruleset (D-069); that is OWNER-ATTESTED and not independently verified from this README.

## 12. Git Workflow and Review

Controlling statement ([AGENTS.md](AGENTS.md) section 3, the D-053 form): header `type(scope): summary` (types feat, fix, docs, refactor, test, build, ci, chore, perf, revert, security; at most 90 characters; an optional `[KOS-SKILL-NNN]` suffix must match the footer), exactly one `Task:` or `Tasks:` footer line, and `Tasks: None (reason)` only on a docs or chore commit that implements no task; merge by merge commit; pull requests use `.github/PULL_REQUEST_TEMPLATE.md`. [CONTRIBUTING.md](CONTRIBUTING.md) repeats the same rule. Enforcement: `commit-message-check` rejects only AI-session trailers and links; the format (rule R01) is checked by the `pr-acceptance-gate` report, whose `.github/kritva-gate.json` records the commit standard as adopted (the PR gate treats a missing footer as a failure). Work on a branch and open a pull request; do not push to `main`. Required checks and approvals are in section 11; the Code Owner reviews ([.github/CODEOWNERS](.github/CODEOWNERS)); with one owner the PR author cannot self-approve, so use the owner bypass or a second reviewer.

## 13. Safety and Security

No implementation and no safety case exist at this planning stage: the repository contains no software that runs and no hardware, and it makes no safety claim. The planned contract can still influence what other software does, so its safety implications need human review when it is designed. The planning records state that any hardware-in-loop or physical validation claim stays gated on program milestone V2-M6 (HOLD) and that no architecture or safety reviewer was assigned when the criteria were written (program decision PD-007, since resolved on an interim basis by D-047: both roles are assigned to the owner). Software acceptance, tests, simulation and mocks are never described as hardware or safety validation. Skill describes how capabilities are declared and executed; conformance of a manifest is a software property and does not show that an executed skill is safe on a robot.

**Reporting a vulnerability:** follow [SECURITY.md](SECURITY.md). It names GitHub private vulnerability reporting as the first route and gives a direct-contact fallback. The Security Owner reports having tested the reporting route on 18 October 2026 (D-068); that is ATTESTED, not independently verified, and nothing here promises a response time. Never put details of an unfixed vulnerability in a public issue, pull request or commit message.

- Never commit secrets, private keys, tokens, passwords or production data. The `secret-scan` workflow runs on pull requests and on pushes to `main`.
- If a secret is committed by mistake, tell the Security Owner at once; removing it in a later commit does not make it safe.

## 14. Release and Versioning

No release exists. The contract document and schemas are drafts at `0.1.1-draft`. Two tags mark drafts, not releases: `v0.1.0` (preview, 0.1.0-draft) and `v0.1.1-draft`, an annotated, unsigned pre-release tag on commit `80957f0dad5f04b2220c5f286e79329b22fb23b1` (Owner decision of 2026-12-21; signed tags begin with the next release). KOS-SKILL-001 acceptance evidence (D-226) stays pinned to commit `ef4924a492a62f604b1139097464e27f8891f29a`; no Skill artifact release version or release tag is established. The plan is annotated SemVer tags (`vMAJOR.MINOR.PATCH`) created only after the approved merge, with contracts versioned independently of program phases and a MAJOR version for a breaking contract change ([AGENTS.md](AGENTS.md) sections 2 and 6). A milestone closes only through an approved completion record. This README records no release state.

## 15. Ownership and Escalation

| Role | Responsibility |
|---|---|
| Repository owner (Dinesh; `.github/CODEOWNERS`) | Directs the work, decides, approves and merges |
| Security Owner | Handles vulnerability reports and committed secrets |
| Architecture reviewer and safety reviewer | Both roles are assigned to the owner on an interim basis (D-047); that is not independent review, and the independence requirement remains unmet; the CODEOWNERS comments say the same (D-065) |
| Implementers (people and agents) | Implement approved scope, record evidence and follow `AGENTS.md` |

## 16. Related Repositories and References

| Repository | Relationship |
|---|---|
| [kritva-program](https://github.com/KritvaOS/kritva-program) | Program plan, baseline, decisions, repository pipeline, README standard |
| [kritva-core](https://github.com/KritvaOS/kritva-core) | Platform foundation (planned dependency) |
| [kritva-mind](https://github.com/KritvaOS/kritva-mind) and [kritva-motion](https://github.com/KritvaOS/kritva-motion) | Mind and Motion contracts (planned dependencies) |

## 17. License

The [LICENSE](LICENSE) file is the Apache License 2.0. Copyright (c) 2026 Kritva Robotics Private Limited. The owner confirmed Apache-2.0 as the licence of this repository (program decision D-064, which closes PD-013), and [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) section 9 says the same.
