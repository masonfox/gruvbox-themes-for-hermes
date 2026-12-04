## 1. Implementation

- [x] 1.1 Add `scripts/check_version_bump.py` (stdlib only)
- [x] 1.2 Add `version-bump` job to ci.yml (pull_request only)
- [x] 1.3 Add `.github/workflows/release.yml`
- [x] 1.4 Bump `palettes.json` meta.version to 1.1.0 and regenerate
- [x] 1.5 README "Releasing" section

## 2. Rollout

- [ ] 2.1 PR green; require `version-bump` on main via branch protection
- [ ] 2.2 After merge: `v1.1.0` tag + Release exist on the merged commit
- [ ] 2.3 Bump PR #2 to 1.1.1 and rebase
