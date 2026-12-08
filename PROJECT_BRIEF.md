# Project brief

SismoDelta is a change bulletin for maintainers of earthquake maps and bulletins. A rolling feed shows the latest records. Editors need to know which entries and revisions appeared between captures so they can decide what to update.

**Audience.** A maintainer who can run a CLI, and scripts that consume the JSON output.

**Scope.** Capture the global M4.5+ USGS feed for the past seven days, store observations in SQLite, compare exact catalog IDs, track magnitude, depth, and review status, and deliver text and JSON reports with an offline demo.

**Outside the current scope.** Forecasts, emergency alerts, a custom map, a live web service, scheduled capture, full catalog history, and automatic reconciliation of source IDs. The personal interview script stays local.

**Architecture.** Validate raw GeoJSON before import. SQLite keeps timestamped snapshots and observations. A query finds the last observation of each ID. Text and JSON render the same result. The [roadmap](ROADMAP.md) defines when the architecture should evolve.

The [goals](GOALS.md) define value and evidence. The [requirements](REQUIREMENTS.md) define the behavior that each delivery must preserve.
