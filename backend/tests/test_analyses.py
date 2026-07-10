from fastapi.testclient import TestClient

from ingredient_helper.main import app
from ingredient_helper.settings import settings


def test_create_analysis_accepts_valid_image() -> None:
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", b"fake-png-bytes", "image/png")},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["analysis_id"]
    assert body["model_profile"] == "stub-upload-validation"
    assert body["schema_valid"] is True
    assert body["cache"] == "miss"
    assert body["estimated_cost_usd"] == 0.0
    assert body["result"]["ingredient"]["english_name"] == "Image received"
    assert body["result"]["common_uses"]
    assert body["result"]["recipe_ideas"]
    assert body["result"]["warnings_or_uncertainties"]


def test_create_analysis_rejects_unsupported_image_type() -> None:
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.gif", b"fake-gif-bytes", "image/gif")},
    )

    assert response.status_code == 415
    assert response.json() == {
        "detail": "Unsupported image type. Upload a JPEG, PNG, or WebP image."
    }


def test_create_analysis_rejects_empty_image() -> None:
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", b"", "image/png")},
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "Image upload is empty."}


def test_create_analysis_rejects_large_image() -> None:
    client = TestClient(app)
    oversized_image = b"x" * (settings.max_upload_bytes + 1)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", oversized_image, "image/png")},
    )

    assert response.status_code == 413
    assert response.json() == {
        "detail": "Image is too large. Maximum upload size is 5 MB."
    }
