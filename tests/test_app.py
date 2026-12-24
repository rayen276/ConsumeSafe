import pytest

from app import create_app
from app.catalog import load_catalog, search


@pytest.fixture
def client():
    return create_app().test_client()


def page(client, query):
    return client.get("/", query_string={"q": query}).get_data(as_text=True)


@pytest.mark.parametrize("query", ["Activia — Danone", "DANONE", "coca-cola"])
def test_listed_product_shows_alternatives(client, query):
    html = page(client, query)
    assert "SUR LA LISTE DE BOYCOTT" in html
    assert "ALTERNATIVES TUNISIENNES" in html


def test_unlisted_product(client):
    html = page(client, "Boga")
    assert "NON BOYCOTTÉ" in html
    assert "ALTERNATIVES TUNISIENNES" not in html


@pytest.mark.parametrize("query", ["inconnu", "a", "chocolat"])
def test_unknown_product(client, query):
    assert "Produit inconnu" in page(client, query)


def test_input_is_escaped(client):
    assert "<script>" not in page(client, "<script>alert(1)</script>")


def test_health_and_headers(client):
    response = client.get("/health")
    assert response.json == {"status": "ok"}
    assert "Content-Security-Policy" in response.headers


@pytest.mark.parametrize("query, brand", [
    ("danoun", "Danone"), ("DANON", "Danone"), ("Dànone!", "Danone"), ("دانون", "Danone"),
    ("cocacola", "Coca-Cola"), ("koka cola", "Coca-Cola"), ("كُوكَا كُولَا", "Coca-Cola"), ("بوقا", "Boga"),
])
def test_typos_and_arabic(query, brand):
    assert search(load_catalog(), query)["brand"] == brand


@pytest.mark.parametrize("name", ["qawem", "keffieh", "gaza"])
def test_images_are_served(client, name):
    assert client.get(f"/static/img/{name}.png").status_code == 200


@pytest.mark.parametrize("query", ["Vitalait", "vitalai", "Natilait", "Safia", "Boga Cidre"])
def test_safe_products(client, query):
    html = page(client, query)
    assert "NON BOYCOTTÉ" in html
    assert "SUR LA LISTE DE BOYCOTT" not in html
