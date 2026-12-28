# Changelog

Every release of venom-validator is listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/). Releases live on the branch of their line
(`0.x`, `1.x`) and each one is tagged, so any version can be installed,
read and patched:

    pip install "venom-validator==0.0.2"
    git checkout v0.0.1

## [Unreleased]

## [1.0.0] - 2026-12-28

The first stable release. Everything documented keeps working in every 1.x release; the
[API stability page](https://venom.twelveai.app/docs/1.x/stability) says exactly what that covers.

### Changed

- **Breaking.** `validated()` leaves out keys of a nested array that no rule names.
  `Validator.includeUnvalidatedArrayKeys()` returns them as before.
- Tested on Python 3.11 to 3.15.

## [0.0.5] - 2026-12-22

### Fixed

- `tzdata` is installed on Windows, where `zoneinfo` has no time zone database of its own, so the
  `timezone` rule works there.

### Added

- The package ships a `py.typed` marker, so type checkers read its type hints.

## [0.0.4] - 2026-12-22

### Security

- `UploadedFile.storeAs()` refuses a name that would put the file outside the folder it was given:
  `../`, an absolute path, a drive letter or backslashes. A name taken from
  `getClientOriginalName()` could otherwise write anywhere the app can.

## [0.0.3] - 2026-12-11

### Added

- The `doesnt_contain` rule, as in Laravel 12: an array passes when it holds none of the given values, as `'tags': 'doesnt_contain:spam,ads'`.

## [0.0.2] - 2026-12-09

### Changed

- Piravel is now Venom. This package was published as `piravel-validation` 0.0.1 and is now `venom-validator` (`pip install venom-validator`). Nothing else changed.

## [0.0.1] - 2026-12-09

The first release. Validation.

[Unreleased]: https://github.com/Laozofficial/venom-validator/compare/v0.0.3...0.x
[0.0.3]: https://github.com/Laozofficial/venom-validator/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/Laozofficial/venom-validator/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/Laozofficial/venom-validator/releases/tag/v0.0.1
