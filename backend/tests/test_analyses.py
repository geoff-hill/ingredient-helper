import json

from fastapi.testclient import TestClient

from ingredient_helper.analysis import ModelAnalysis, ModelConfigurationError
from ingredient_helper.main import app
from ingredient_helper.schemas import AnalysisResult, Ingredient
from ingredient_helper.settings import settings


async def _fake_analyze_ingredient_image(
    *, image_bytes: bytes, content_type: str
) -> ModelAnalysis:
    assert image_bytes == b"fake-png-bytes"
    assert content_type == "image/png"
    return ModelAnalysis(
        result=AnalysisResult(
            ingredient=Ingredient(
                english_name="Lotus root",
                native_name="",
                pinyin="",
                category="vegetable",
                region_or_cuisine="East Asian",
            ),
            explanation="A crisp root vegetable with a mild, slightly sweet taste.",
            common_uses=["Stir-fries", "Soups"],
            recipe_ideas=["Lotus root stir-fry", "Lotus root soup", "Lotus root chips"],
            beginner_recommendation="Slice thinly and stir-fry until just tender.",
            warnings_or_uncertainties=["Identification is based on the submitted image."],
        ),
        model_profile="test-profile",
        provider_model="test-provider-model",
        provider_response_id="provider-response-123",
        prompt_tokens=100,
        completion_tokens=50,
        total_tokens=150,
        estimated_cost_usd=0.0012,
        retry_count=0,
    )


def test_create_analysis_accepts_valid_image(monkeypatch) -> None:
    monkeypatch.setattr(settings, "evaluation_log_enabled", False)
    monkeypatch.setattr(
        "ingredient_helper.main.analyze_ingredient_image",
        _fake_analyze_ingredient_image,
    )
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", b"fake-png-bytes", "image/png")},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["analysis_id"]
    assert body["model_profile"] == "test-profile"
    assert body["provider_model"] == "test-provider-model"
    assert body["provider_response_id"] == "provider-response-123"
    assert body["schema_valid"] is True
    assert body["cache"] == "miss"
    assert body["estimated_cost_usd"] == 0.0012
    assert body["prompt_tokens"] == 100
    assert body["completion_tokens"] == 50
    assert body["total_tokens"] == 150
    assert body["retry_count"] == 0
    assert body["result"]["ingredient"]["english_name"] == "Lotus root"
    assert body["result"]["common_uses"]
    assert body["result"]["recipe_ideas"]
    assert body["result"]["warnings_or_uncertainties"]


def test_create_analysis_writes_evaluation_log(monkeypatch, tmp_path) -> None:
    log_path = tmp_path / "evaluations.jsonl"
    monkeypatch.setattr(settings, "evaluation_log_enabled", True)
    monkeypatch.setattr(settings, "evaluation_log_path", str(log_path))
    monkeypatch.setattr(
        "ingredient_helper.main.analyze_ingredient_image",
        _fake_analyze_ingredient_image,
    )
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", b"fake-png-bytes", "image/png")},
    )

    assert response.status_code == 200
    lines = log_path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    entry = json.loads(lines[0])
    assert entry["analysis_id"] == response.json()["analysis_id"]
    assert entry["model_profile"] == "test-profile"
    assert entry["provider_model"] == "test-provider-model"
    assert entry["provider_response_id"] == "provider-response-123"
    assert entry["prompt_tokens"] == 100
    assert entry["completion_tokens"] == 50
    assert entry["total_tokens"] == 150
    assert entry["result_summary"] == {
        "english_name": "Lotus root",
        "category": "vegetable",
        "region_or_cuisine": "East Asian",
        "common_uses_count": 2,
        "recipe_ideas_count": 3,
        "warnings_or_uncertainties_count": 1,
    }


def test_create_analysis_returns_configuration_error(monkeypatch) -> None:
    monkeypatch.setattr(settings, "evaluation_log_enabled", False)

    async def raise_configuration_error(*, image_bytes: bytes, content_type: str) -> ModelAnalysis:
        raise ModelConfigurationError("OpenRouter API key is not configured.")

    monkeypatch.setattr(
        "ingredient_helper.main.analyze_ingredient_image",
        raise_configuration_error,
    )
    client = TestClient(app)

    response = client.post(
        "/analyses",
        files={"image": ("ingredient.png", b"fake-png-bytes", "image/png")},
    )

    assert response.status_code == 503
    assert response.json() == {"detail": "OpenRouter API key is not configured."}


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
