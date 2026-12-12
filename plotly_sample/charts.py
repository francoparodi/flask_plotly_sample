"""Chart definitions.

Each chart is a function returning a :class:`plotly.graph_objects.Figure`.
Figures are built on the server and sent to the browser as JSON, where
Plotly.js renders them; the data never has to be duplicated in JavaScript.
"""

from __future__ import annotations

from collections.abc import Callable

import plotly.graph_objects as go

ChartFactory = Callable[[], go.Figure]

# Sample data: monthly visitors and conversion rate of a fictional website.
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
VISITORS = [1200, 1350, 1610, 1480, 1720, 1905]
CONVERSION_RATE = [2.1, 2.4, 2.2, 2.9, 3.1, 3.4]


def _base_layout(title: str) -> dict:
    return {
        "title": {"text": title},
        "margin": {"l": 50, "r": 20, "t": 50, "b": 40},
        "template": "plotly_white",
    }


def visitors_bar() -> go.Figure:
    """Bar chart of monthly visitors."""
    figure = go.Figure(go.Bar(x=MONTHS, y=VISITORS, name="Visitors"))
    figure.update_layout(**_base_layout("Monthly visitors"), yaxis_title="Visitors")
    return figure


def conversion_line() -> go.Figure:
    """Line chart of the monthly conversion rate."""
    figure = go.Figure(
        go.Scatter(x=MONTHS, y=CONVERSION_RATE, mode="lines+markers", name="Conversion")
    )
    figure.update_layout(**_base_layout("Conversion rate"), yaxis_title="%")
    return figure


def combined() -> go.Figure:
    """Visitors and conversion rate on two y axes."""
    figure = go.Figure()
    figure.add_bar(x=MONTHS, y=VISITORS, name="Visitors")
    figure.add_scatter(
        x=MONTHS, y=CONVERSION_RATE, name="Conversion (%)", mode="lines+markers", yaxis="y2"
    )
    figure.update_layout(
        **_base_layout("Visitors vs conversion"),
        yaxis={"title": {"text": "Visitors"}},
        yaxis2={"title": {"text": "%"}, "overlaying": "y", "side": "right"},
        legend={"orientation": "h", "y": -0.15},
    )
    return figure


CHARTS: dict[str, ChartFactory] = {
    "visitors": visitors_bar,
    "conversion": conversion_line,
    "combined": combined,
}
