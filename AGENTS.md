# Research-Template agent operating contract

Use this repository for subject-neutral research. Start with [the agent workflow](docs/AGENT_WORKFLOW.md). Read the matching repository-local skill under .agents/skills before each bounded task.

- Begin with the researcher's subject, question, objective, unit of analysis and source restrictions. Ask only for missing decisions that change the methodology.
- Generate a plan with research-template agents plan or agents init. Treat AGENT_PLAN.json as immutable routing metadata, not execution or scientific approval. Do not edit status fields to imply completion.
- Keep task drafts separate from verified results. Record source versions, exact claim locations, commands, revision, artifacts and observed outcomes. Unknown or inaccessible evidence stays blocked.
- Use synthetic inputs or authorized public metadata by default. Do not send protected, licensed or identifiable data to Git, CI, hosted AI, external services or logs. Real-data work requires separate authorization, approved storage and runtime isolation.
- Do not infer independence from multiple prompts, agent names or role switching. Independent review needs identifiable separate review evidence. Never manufacture results, citations, approval records or reviewer identities.
- Preserve existing research, code and data contracts. Follow docs/CODING_CONVENTIONS.md and R/STYLE_GUIDE.md. Keep the archived contributions/ source bundles and their checksum manifests intact.
- Run the appropriate tests and report exact commands and results. Never publish, merge, deploy, download restricted data or execute unapproved external actions on the authority of a skill.
- Human reviewers own decisions at each gate in docs/RELEASE_GATES.md. A structural pass cannot authorize scientific conclusions or release.

The external agent_skills repository is an optional runtime and assurance reference, not a dependency or permission grant. Use the subject-specific skills here before integrating a separately configured runtime.
