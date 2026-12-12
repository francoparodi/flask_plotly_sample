import pytest

from plotly_sample.charts import CHARTS


def test_index_has_a_placeholder_per_chart(client):
    response = client.get("/")
    assert response.status_code == 200
    for name in CHARTS:
        assert f'data-src="/api/charts/{name}"'.encode() in response.data


@pytest.mark.parametrize("name", list(CHARTS))
def test_chart_endpoint_returns_plotly_json(client, name):
    response = client.get(f"/api/charts/{name}")
    assert response.status_code == 200
    assert response.mimetype == "application/json"
    body = response.get_json()
    assert set(body) >= {"data", "layout"}
    assert body["data"]


def test_unknown_chart_returns_404(client):
    assert client.get("/api/charts/missing").status_code == 404
