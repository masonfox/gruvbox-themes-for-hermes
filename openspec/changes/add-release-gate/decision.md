# Decision

Disposition: **proceed**. Scope is a direct port of an existing, working scaffold
(hermes-mission-control), pre-approved by Mason for this repo; reviewed against the
card's Done-means.

- Python (not Node) for the check: repo has no Node tooling.
- plugin.yaml is generated, so palettes.json `meta.version` is edited and
  regenerated; all three files are cross-checked.
- First release is `v1.1.0` (the strict-bump gate forces this PR itself to bump);
  1.0.0 stays untagged on purpose.
- Required check context for the new job is `version-bump` (job id, no `name:`).
