# Changelog

All notable changes to this repository are documented here.

The format follows Keep a Changelog, and releases use Semantic Versioning for the collection.

## [Unreleased]

### Added

- `resume-helper`: persistent resume workspaces, focused JD matching, skill-confirmation questions, and project selection across prior variants.
- The original project-bullets workflow, measurement references, helpers, and tests bundled unchanged behind the `project-bullets` mode.
- Workspace persistence tests, module integrity checks, and concise cross-agent usage documentation.

### Fixed

- Resolve a lint failure in .NET version detection with Ruff 0.17.7 and report the failing command in GitHub Actions.
- Compare consistent file timestamps in Windows audits on Python 3.12 and later. Exercise Windows with Python 3.13 in CI.
- Report malformed package metadata, invalid skill YAML, missing licenses, and private plan snapshots during validation.
- Keep job links with Markdown punctuation or spaces usable for duplicate detection and status updates. Reject discovery times that would create unrecognized sections.
- Preserve malformed resume inventory and profile data for repair. Reject new baseline selections in directories the inventory skips.

## [0.2.0] - 2026-09-25

### Added

- `india-software-jobs`: optional candidate profile, India software job and internship discovery, setup/scrap/validate/repair workflows, public source seeds and concise usage guide.
- Local tracker helpers and behavioral tests for preserving manual edits, deduplicating leads and striking confirmed-closed rows without deletion.

### Changed

- Repositioned the collection for Claude Code, Codex, and Antigravity.
- Reworked installation guidance around the portable Agent Skills format.
- Redesigned the repository banner and social preview artwork.

### Fixed

- Keep new rows inside their existing discovery table when users add notes beneath it.
- Always mark alert-only match scores as provisional.

## [0.1.0] - 2026-08-25

### Added

- The public multi-skill repository structure.
- The `build-open-source-software` skill.
- Cross-platform validation, tests, contribution guidance, and security policy.

[Unreleased]: https://github.com/satwiksps/skills/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/satwiksps/skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/satwiksps/skills/releases/tag/v0.1.0
