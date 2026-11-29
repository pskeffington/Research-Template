# Subject-driven research agents

## Initialize a study

From a fresh clone of this template, install Python 3.11+ and the toolkit:

~~~bash
python -m pip install -e '.[all]'
research-template agents list
research-template agents plan --subject "Environmental exposure and health outcomes" \
  --profile public-health --objective inferential
research-template agents init --out artifacts/studies/environment-health \
  --subject "Environmental exposure and health outcomes" \
  --profile public-health --objective inferential --analysis-unit "one participant"
research-template agents check --root artifacts/studies/environment-health
~~~

Choose general, biomedical, public-health, economics, computational, engineering,
humanities or qualitative. Choose a design objective independently of the subject.
For a qualitative or historical inquiry, use descriptive; a mixed-method design
needs a separate protocol decision. The profile is guidance, not a valid method.

The initializer creates the normal blank study plus AGENT_PLAN.json (a
deterministic dependency graph) and AGENT_BRIEF.md (a runtime handoff). It
refuses existing directories. The check detects altered plans, invalid study
metadata and redirected handoff files. It does not read research data.

## Select and deploy the appropriate roles

The repository includes seven portable skills in .agents/skills, discoverable
by compatible project-aware runtimes. Eight task stages share these skills:

| Stage | Skill | Deliverable |
| --- | --- | --- |
| Scope | research-orchestrator | PROTOCOL.md |
| Literature | research-literature | literature_matrix.csv |
| Rights and ethics | research-governance | source_register.csv |
| Methods | research-methods | methods_review.md |
| Analysis | research-analysis | analysis_evidence.md |
| Verification | research-verification | verification.md |
| Reporting | research-reporting | manuscript_draft.md |
| Release review | research-governance | release_review.md |

Start with scope. Literature and governance drafts may proceed separately after
scope review. Methods waits for both. Analysis requires a reviewed method and
appropriate authorization; use synthetic inputs by default. Verification precedes
reporting; release review requires the verification and reporting records.
For each task, retain the task ID, scope, evidence, reviewer and disposition in
a study-local draft ledger. Do not edit the immutable generated plan to assert
execution or approval.

### Codex or another compatible agent runtime

Open the template checkout as the working directory, with the study inside it.
Start a configured, authorized agent session (for example, the Codex CLI)
and supply this instruction:

> Read AGENTS.md, docs/AGENT_WORKFLOW.md and the study's AGENT_BRIEF.md.
> Inspect AGENT_PLAN.json, load the research-orchestrator skill, and execute only
> the first unblocked, researcher-approved task. Return its evidence and blockers.
> Do not access restricted data or perform external writes.

Replace the example study path with your chosen workspace. The local skill files
are the authoritative research procedures for this template. If the runtime
supports actual multi-agent delegation, the orchestrator can hand off bounded
tasks with separate working scopes and observed evidence; otherwise run roles
sequentially. A plan or skill is not an agent process. No credentials, model
backend or automatic agent execution are required by the CLI. Network, file and
tool permissions must be explicitly configured in the runtime.

The companion [agent_skills repository at the inspected revision](https://github.com/pskeffington/agent_skills/tree/e8593f00ee269258bacd19668aa0f96d4385622b)
provides optional engineering research, task contracts, security assurance,
scientific reporting QA, independent verification and release gates. Its
[task schema](https://github.com/pskeffington/agent_skills/blob/e8593f00ee269258bacd19668aa0f96d4385622b/schemas/task-contract.schema.json)
is a separate interface. Do not submit AGENT_PLAN.json as a compatible runtime
task contract. Adapt each bounded task to the runtime's documented schema and
verify the base commit, permitted paths, isolation and approval references.
Do not download or execute remote skills automatically.

## Evidence and authority

Read [data access and security](DATA_ACCESS_AND_SECURITY.md) and [release
gates](RELEASE_GATES.md). Only authorized public metadata and synthetic data are
permitted by this plan. Real-data studies require a separate approved workflow.
Never add sensitive study titles, records, unpublished findings or credentials
to a public repository or external model. Ignored paths are not security controls.
The plan defaults to blocked release, and agent output cannot grant approval.
