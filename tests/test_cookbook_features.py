import importlib

from mindful_diabetes import create_app
from mindful_diabetes.cookbooks import ARTICLE_COOKBOOK_INTROS, COOKBOOKS


def test_recommended_articles_have_contextual_cookbook_feature():
    client = create_app({"TESTING": True}).test_client()
    for slug in ARTICLE_COOKBOOK_INTROS:
        response = client.get(f"/{slug}/")
        assert response.status_code == 200, slug
        assert b'class="cookbook-article-feature"' in response.data, slug
        assert b"/books/diabetic-diets-2027/" in response.data, slug
    assert b'class="cookbook-article-feature"' not in client.get('/sleep-and-diabetes-management/').data


def test_featured_edition_switch_preserves_historical_announcement(monkeypatch):
    app_module = importlib.import_module("mindful_diabetes.app")
    future = dict(COOKBOOKS[0], slug="example-2028", year="2028", edition="2028 Edition", recipe_count=200,
                  paperback_url="https://example.com/paperback", hardcover_url="https://example.com/hardcover")
    monkeypatch.setattr(app_module, "COOKBOOKS", [*COOKBOOKS, future])
    monkeypatch.setattr(app_module, "CURRENT_COOKBOOK_SLUG", future["slug"])
    client = create_app({"TESTING": True}).test_client()
    for path in ("/", "/free-guides/mindful-plate/", "/mindful-eating/", "/memovela/"):
        data = client.get(path).data
        assert b"/books/example-2028/" in data, path
        assert b"200 recipes" in data, path
    home = client.get('/').data
    assert b'https://example.com/paperback' in home
    assert b'https://example.com/hardcover' in home
    historic = client.get('/diabetic-diets-cookbook-partnership/').data
    assert b'jsmcoop.com/books/diabetic-diets-2027/preorder/?format=paperback' in historic
    assert b'https://example.com/paperback' not in historic
    detail = client.get('/books/example-2028/').data
    assert b'2028 Edition' in detail and b'https://example.com/hardcover' in detail
