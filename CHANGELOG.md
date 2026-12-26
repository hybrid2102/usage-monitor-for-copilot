# Changelog

All notable changes to Usage Monitor for Copilot are documented here. The project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.4.1] - 2026-12-26

Brings over the changes of Usage Monitor for Claude 1.28.1 that apply to Copilot.

### Fixed

- On Windows, closing the detail popup while it is refreshing no longer leaves the spinning refresh icon running in the hidden window, where it kept the graphics card busy until you opened the popup again.
- "Test event commands" now sends 100% as the usage before the reset, so a reset command that only runs when the limit was reached can be tested from the menu.

## [0.4.0] - 2026-12-22

Brings over the changes of Usage Monitor for Claude 1.23.0 to 1.28.0 that apply to Copilot.

### Added

- **Refresh now** button in the detail popup and entry in the tray menu.
- [Forecast chart](docs/configuration.md#forecast-chart) (`forecast_chart`): shows your usage so far and where your pace leads by the reset, based on the hours in which you usually use Copilot.
- [Work-hour pacing](docs/configuration.md#work-hour-pacing) (`active_schedule`): the time marker, warning color, and time-aware alerts count only your working hours.
- [MCP server](docs/mcp-server.md) (`mcp_server`): Copilot can check your remaining quota before it starts expensive work.
- `popup_fields` accepts exclusions such as `"-chat"`.
- `build.py` can code sign the executable when a certificate is configured.

### Changed

- The tray tooltip no longer shows reset times, which stay in the detail popup. A quota that is not available gives its place in the tooltip and the tray icon to the next quota of the popup.
- During a rate limit the tray icon keeps the last numbers, and the app waits as long as the server asks, up to one hour.
- A pinned popup no longer keeps the normal polling cadence while nobody is at the computer.
- On KDE Plasma, a left-click on the tray icon opens the detail popup.

### Fixed

- On Windows, keystrokes in other apps no longer go missing while the detail popup is open.
- On Windows, the detail popup opens again after the app has been running for a long time, and is no longer cut off when the text size is above 100%.
- On Windows, notifications show the app logo instead of the live tray icon, and a long tooltip no longer stops all updates.
- On Linux, the detail popup opens above a bottom panel, is no longer cut off at fractional scales, and no longer leaves about 200 MB behind each time it opens.

## [0.3.3] - 2026-10-26

### Fixed

- The displayed usage still stopped updating until a restart, despite 0.3.2. Newer Copilot CLIs (verified on 1.0.103) answer `account.getQuota` from an on-disk cache (`copilot-user-cache.json`) that they never refresh, so even a freshly started server returned the old numbers. The monitor now runs the CLI with its own cache directory under the local app-data folder and clears that cache before every poll; the user's own Copilot CLI cache is left untouched. The first poll after installing or updating the CLI takes a few extra seconds while the CLI unpacks itself (about 200 MB) into that directory.

## [0.3.2] - 2026-09-17

### Fixed

- The displayed usage stopped updating while the app was running: usage made elsewhere (another machine, the IDE) only showed up after a restart. `copilot --server` answers `account.getQuota` from a snapshot taken once at process start and never refreshes it, so the monitor now stops the server after every poll and starts a fresh one for the next, at the cost of about two seconds of subprocess startup per poll.

## [0.3.1] - 2026-09-14

### Fixed

- A `copilot --server` subprocess that goes unresponsive without exiting could block the polling thread forever with no visible error, freezing the displayed usage until the app was restarted. A watchdog now force-disconnects a stuck request after its timeout elapses, so the failure surfaces and the client reconnects on its own.
- The app version shown in the popup footer had been stuck at `0.1.0` since the 0.2.0 release; it now reports the actual running version.

## [0.3.0] - 2026-09-09

### Added

- Monthly pace markers and countdowns for all Copilot quota bars, based on the elapsed portion of the local calendar month.
- Time-aware warning colors when quota consumption is ahead of the monthly pace, plus the synthesized reset timestamp in event-command variables.

### Changed

- The monitor continues to ignore Copilot CLI `resetDate` values because they reflect the request time; it now derives the next local month boundary instead.

## [0.1.0] - 2026-09-07

### Added

- Initial GitHub Copilot-focused fork of Usage Monitor for Claude.
- Credential-free integration with `copilot --server`, authenticated locally with a random connection token generated fresh for every run.
- Per-category Copilot quota discovery (chat, code completions, premium requests, and any further category GitHub adds) through `account.getQuota`.
- GitHub Copilot CLI version detection.
- Distinct wing/chevron application and notification icons, set apart from the Claude ("C") and Codex (">") monitors', plus a green tray-icon palette.
- Windows executable packaging and Linux source launcher.
- Automated tests, Windows/Linux CI, and tagged Windows release builds.

### Security

- The monitor never reads or stores Copilot access tokens, refresh tokens, credential files, or browser cookies.
- Each run generates its own random connection token and hands it to the `copilot --server` subprocess only through its environment, closing the open local port the CLI otherwise leaves for any local process to connect to.

## Upstream history

This project derives from [Usage Monitor for Claude](https://github.com/jens-duttke/usage-monitor-for-claude). Its earlier history remains available in Git and its copyright notice remains in the MIT license.

[Unreleased]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.4.1...HEAD
[0.4.1]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.3.3...v0.4.0
[0.3.3]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/hybrid2102/usage-monitor-for-copilot/compare/v0.2.0...v0.3.0
[0.1.0]: https://github.com/hybrid2102/usage-monitor-for-copilot/releases/tag/v0.1.0
