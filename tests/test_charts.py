import plotly.graph_objects as go
import pytest

from plotly_sample.charts import CHARTS, MONTHS, VISITORS, combined


@pytest.mark.parametrize("name", list(CHARTS))
def test_every_chart_builds_a_figure_with_data(name):
    figure = CHARTS[name]()
    assert isinstance(figure, go.Figure)
    assert figure.data
    assert figure.layout.title.text


def test_visitors_chart_uses_sample_data():
    (bar,) = CHARTS["visitors"]().data
    assert list(bar.x) == MONTHS
    assert list(bar.y) == VISITORS


def test_combined_chart_has_secondary_axis():
    figure = combined()
    assert [trace.type for trace in figure.data] == ["bar", "scatter"]
    assert figure.data[1].yaxis == "y2"
    assert figure.layout.yaxis2.overlaying == "y"
