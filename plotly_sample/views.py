"""HTTP routes: the dashboard page and a JSON endpoint per chart."""

from flask import Blueprint, Response, abort, render_template

from plotly_sample.charts import CHARTS

bp = Blueprint("views", __name__)


@bp.get("/")
def index():
    return render_template("index.html", chart_names=list(CHARTS))


@bp.get("/api/charts/<name>")
def chart(name: str):
    factory = CHARTS.get(name)
    if factory is None:
        abort(404)
    # Figure.to_json uses Plotly's encoder, which handles numpy and datetime values.
    return Response(factory().to_json(), mimetype="application/json")
