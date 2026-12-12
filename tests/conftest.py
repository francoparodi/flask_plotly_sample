import pytest

from plotly_sample import create_app


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()
