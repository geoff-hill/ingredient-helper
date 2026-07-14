import json
import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from ingredient_helper.schemas import AnalysisResponse
from ingredient_helper.settings import settings


logger = logging.getLogger("uvicorn.error")


def record_analysis(analysis: AnalysisResponse) -> None:
    if not settings.evaluation_log_enabled:
        return

    path = Path(settings.evaluation_log_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[2] / path

    entry = _evaluation_entry(analysis)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(entry, sort_keys=True) + "\n")
    except OSError as error:
        logger.warning(
            "Evaluation log write failed: path=%s error=%s",
            path,
            error,
        )


def _evaluation_entry(analysis: AnalysisResponse) -> dict[str, Any]:
    result = analysis.result
    return {
        "timestamp": datetime.now(UTC).isoformat(),
        "analysis_id": analysis.analysis_id,
        "model_profile": analysis.model_profile,
        "provider_model": analysis.provider_model,
        "provider_response_id": analysis.provider_response_id,
        "latency_ms": analysis.latency_ms,
        "estimated_cost_usd": analysis.estimated_cost_usd,
        "prompt_tokens": analysis.prompt_tokens,
        "completion_tokens": analysis.completion_tokens,
        "total_tokens": analysis.total_tokens,
        "retry_count": analysis.retry_count,
        "schema_valid": analysis.schema_valid,
        "cache": analysis.cache,
        "result_summary": {
            "english_name": result.ingredient.english_name,
            "category": result.ingredient.category,
            "region_or_cuisine": result.ingredient.region_or_cuisine,
            "common_uses_count": len(result.common_uses),
            "recipe_ideas_count": len(result.recipe_ideas),
            "warnings_or_uncertainties_count": len(result.warnings_or_uncertainties),
        },
    }
