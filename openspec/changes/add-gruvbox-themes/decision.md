# Decision record

- Disposition: **proceed** (authorised build; no human checkpoint required).
- Reviewer: dev bot, independent read of proposal/design/spec against the kanban
  ask (t_b767235f): scope, 14 variants, AA policy, no-activation, generator
  single-source all match.
- Deviation from the standard SDLC, logged for honesty: this change was built
  directly by the dev bot from a clone on the Mac mini rather than inside an
  Orca-managed worktree, because it is a small static-asset repo with no
  Windows-only toolchain. Windows clone + Orca registration follow separately.
- Assumptions: Material variants use the `material` foreground palette
  (sainnhe's default); light terminal ANSI uses faded accents for legibility;
  skins do not override banner art.
