## ADDED Requirements

### Requirement: Automatic tag and release
Every push to main SHALL create an annotated tag `vX.Y.Z` and a GitHub Release
for the version in `plugin.yaml`, and SHALL never move an existing tag.

#### Scenario: New version merged
- **WHEN** a commit with an unreleased version lands on main
- **THEN** tag `vX.Y.Z` points at that commit and a Release exists

#### Scenario: Re-run on the same commit
- **WHEN** the workflow re-runs and the tag already points at the commit
- **THEN** no tag is created and a Release is created only if missing

#### Scenario: Version not bumped
- **WHEN** the tag already exists on a different commit
- **THEN** the workflow fails and leaves the tag untouched

### Requirement: Version-bump gate
A pull request SHALL fail the `version-bump` check unless its version is
strictly greater than main's version and than all existing `vX.Y.Z` tags, and
`plugin.yaml`, `palettes.json` and `desktop/plugin.js` agree.

#### Scenario: Un-bumped PR
- **WHEN** a PR leaves the version equal to main's
- **THEN** the check fails with instructions to bump `palettes.json` and regenerate

### Requirement: Required checks
Main's branch protection SHALL require `generated-files-in-sync` and
`version-bump`, with enforce_admins disabled.

#### Scenario: Protection query
- **WHEN** the protection of main is read via the GitHub API
- **THEN** required contexts list both checks and enforce_admins is false
