# Flask + Plotly Sample

[![CI](https://github.com/francoparodi/flask_plotly_sample/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/flask_plotly_sample/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A small reference for serving interactive [Plotly](https://plotly.com/python/)
charts from a Flask application. Figures are built in Python, exposed as JSON
and rendered in the browser by Plotly.js.

## How it works

```
charts.py (Figure) ──► GET /api/charts/<name> (Figure.to_json) ──► fetch() ──► Plotly.newPlot
```

- **`plotly_sample/charts.py`** – one function per chart, registered in the
  `CHARTS` dictionary. Adding a chart means adding a function and a registry
  entry; the page and the API pick it up automatically.
- **`plotly_sample/views.py`** – `GET /` renders one placeholder per chart;
  `GET /api/charts/<name>` returns the figure (data and layout) as JSON, or
  `404` for an unknown name.
- **`plotly_sample/static/js/charts.js`** – fetches each figure and renders it
  responsively, showing an error message if the request fails.

Serving figures from an API instead of inlining them in the template keeps the
page light, lets charts load in parallel and makes the data reusable by other
clients.

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/flask_plotly_sample.git
cd flask_plotly_sample
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python wsgi.py               # http://127.0.0.1:5000
```

Production:

```sh
pip install -e ".[prod]"
gunicorn -w 2 -b 0.0.0.0:8080 wsgi:app
```

## API

| Method | Path                  | Response                                  |
| ------ | --------------------- | ----------------------------------------- |
| GET    | `/api/charts/<name>`  | Plotly figure JSON (`data`, `layout`).    |

Available charts: `visitors`, `conversion`, `combined`.

## Development

```sh
pre-commit install
pytest --cov
```

## License

Released under the [MIT License](LICENSE).
