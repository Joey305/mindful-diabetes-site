from mindful_diabetes import create_app
from mindful_diabetes.memovela_sync import resource_payload


def test_cookbook_is_selected_for_memovela():
    app = create_app({"TESTING": True})
    post = app.config["CONTENT"].posts_by_slug["diabetic-diets-cookbook-partnership"]
    assert post["memovela_sync"] is True
    assert post["memovela_resource_blurb"]
    payload = resource_payload(post, "https://mindfuldiabetes.org")
    assert "JSM Cooperative Corporation" in payload["resource"]["blurb"]
    assert [link["title"] for link in payload["resource"]["links"]] == ["Order your hardcover", "Order your paperback"]
    assert [link["url"].split("format=")[-1] for link in payload["resource"]["links"]] == ["hardcover", "paperback"]


def test_release_sync_reports_failures(monkeypatch):
    app = create_app({"TESTING": True})
    calls = []

    def sync(_config, item):
        calls.append(item["slug"])
        if item["slug"] == "diabetic-diets-cookbook-partnership":
            return {"status": "failed", "message": "Delivery failed."}
        return {"status": "synced", "message": "Delivered."}

    monkeypatch.setattr("mindful_diabetes.memovela_sync.sync_published_post", sync)
    result = app.test_cli_runner().invoke(args=["sync-memovela-marked-articles"])
    assert "diabetic-diets-cookbook-partnership" in calls
    assert result.exit_code != 0
    assert "Memovela sharing failed" in result.output
