# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog] and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
> Highlights information that users should take into account, even when skimming.

> [!TIP]
> Optional information to help a user be more successful.

> [!IMPORTANT]
> Crucial information necessary for users to succeed.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advised about risks or negative outcomes of certain actions.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Added

- Task to cleanup empty eveonline data from the database
  - Remove any character that does not belong to a user
  - Remove any corporation that does not have any members
  - Remove any alliance that does not have any corporations

### Removed

- Support for Python 3.11

## [0.0.5] - 2026-07-07

### Added

- Support for Python 3.14

## [0.0.4] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Removed

- Support for Alliance Auth v4

## [0.0.3] - 2026-05-08

### Removed

- Upper dependency limit for Alliance Auth

## [0.0.2] - 2026-02-09

### Added

- Error handling for the task queue, so that the cache is still set, even if the task fails.

## [0.0.1] - 2026-02-08

**Initial Release**

### Added

- Cleanup of closed corporations
- Cleanup deleted characters

<!-- Links to be updated upon release -->

[0.0.1]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/commits/v0.0.1 "v0.0.1"
[0.0.2]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/compare/v0.0.1...v0.0.2 "v0.0.2"
[0.0.3]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/compare/v0.0.2...v0.0.3 "v0.0.3"
[0.0.4]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/compare/v0.0.3...v0.0.4 "v0.0.4"
[0.0.5]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/compare/v0.0.4...v0.0.5 "v0.0.5"
[in development]: https://github.com/terra-nanotech/tn-nt-auth-housekeeping/compare/v0.0.5...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"
