# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-12

### Added
- Application factory and blueprint, replacing the module-level app.
- Chart registry (`charts.py`) with three sample figures, including a chart
  with two y axes.
- JSON endpoint `GET /api/charts/<name>`; the page fetches each figure
  asynchronously and shows an error message if loading fails.
- Test suite (pytest) for the figures and the routes.
- README, MIT license and this changelog.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `plotly_sample`.
- Figures are built with `plotly.graph_objects.Figure` and serialized with
  `Figure.to_json()`, so the layout travels with the data.
- Plotly.js pinned to a specific 2.x release instead of the frozen
  `plotly-latest` bundle; deprecated `Plotly.plot` replaced with
  `Plotly.newPlot`.
- Upgraded to Flask 3.

### Removed
- pandas and d3 dependencies, which were not needed.

## [0.1.0] - 2020-05-03

### Added
- First version: a single bar chart rendered with Plotly.

[1.0.0]: https://github.com/francoparodi/flask_plotly_sample/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/flask_plotly_sample/releases/tag/v0.1.0
