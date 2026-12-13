# AI-Powered PMO — Illustrative Portfolio Project

A practical operating model for using AI-assisted workflows to improve program governance, executive reporting, risk visibility, and cross-team coordination.

> **Portfolio disclaimer:** This is a fictional, illustrative reference implementation. It contains no employer, customer, or proprietary information. AI outputs require human review and approval.

## Interactive demonstration
[Open the sample Program Health Dashboard](dashboard/index.html) — filter milestones by status and print the view.

## Risk scoring demonstration
See the [risk scoring model and instructions](risk-scoring/README.md). The Python example calculates probability × impact scores from fictional CSV data.

## Business problem
Large technology programs often rely on fragmented status updates, inconsistent RAID logs, manual executive reporting, and late discovery of cross-team blockers.

## Proposed solution
1. Standardize project, milestone, risk, issue, assumption, decision, and dependency data.
2. Use approved AI tools to summarize updates and identify missing or contradictory information.
3. Generate a concise weekly executive view with RAG status, milestone confidence, top risks, decisions needed, and recovery actions.
4. Keep accountable owners responsible for validating source data and approving actions.

## Operating cadence
| Cadence | Activity | Output |
|---|---|---|
| Daily | Workstream updates and blocker review | Updated actions and dependencies |
| Weekly | PMO review and AI-assisted synthesis | Executive status report |
| Biweekly | Cross-team dependency forum | Agreed owners and due dates |
| Monthly | Steering committee | Decisions, escalations, forecast |

## Governance and controls
- Use only approved enterprise data sources and AI services.
- Do not place confidential, regulated, or personal data into unapproved tools.
- Preserve source links and timestamps for generated summaries.
- Require human approval before publishing reports or changing plans.
- Track data quality, adoption, and reporting effort.

## Included artifacts
- [RAID register template](templates/raid-register.csv)
- [Weekly executive status template](templates/weekly-executive-status.md)
- [Illustrative workflow](workflow.md)
- [Interactive dashboard](dashboard/index.html)
- [Risk scoring model](risk-scoring/README.md)

## Example AI prompts
**Weekly synthesis:** “Using only the supplied workstream updates, summarize progress against committed milestones. Separate confirmed facts from assumptions. List the top risks, dependencies, decisions required, owner, and due date. Flag missing or conflicting data; do not invent status.”

**Risk quality check:** “Review this risk register for missing owners, vague mitigation actions, missing dates, and risks without measurable triggers. Recommend questions for the accountable owner; do not change source records.”

## Implementation approach
Start with one program and a small set of trusted data sources. Establish data definitions and approval controls before automating broader reporting. Expand only after validating accuracy and adoption.
