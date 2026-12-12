"""Flask + Plotly sample: server-side figures rendered by Plotly.js."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from flask import Flask

from plotly_sample import views

__version__ = "1.0.0"


def create_app(config: Mapping[str, Any] | None = None) -> Flask:
    """Application factory."""
    app = Flask(__name__)
    if config:
        app.config.update(config)
    app.register_blueprint(views.bp)
    return app
