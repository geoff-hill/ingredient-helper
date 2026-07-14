import logging
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from ingredient_helper.analysis import (
    ModelConfigurationError,
    ModelProviderError,
    analyze_ingredient_image,
)
from ingredient_helper.evaluation_log import record_analysis
from ingredient_helper.logging_config import configure_logging
from ingredient_helper.schemas import AnalysisResponse, HealthResponse
from ingredient_helper.settings import settings

configure_logging()
logger = logging.getLogger("uvicorn.error")

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="ingredient-helper-api",
        environment=settings.environment,
    )


@app.post("/analyses", response_model=AnalysisResponse)
async def create_analysis(image: UploadFile = File(...)) -> AnalysisResponse:
    started_at = perf_counter()
    analysis_id = str(uuid4())
    image_bytes = await _read_validated_image(image)
    content_type = image.content_type or "application/octet-stream"
    logger.info(
        "Analysis started: analysis_id=%s content_type=%s image_bytes=%s",
        analysis_id,
        content_type,
        len(image_bytes),
    )

    try:
        analysis = await analyze_ingredient_image(
            image_bytes=image_bytes,
            content_type=content_type,
        )
    except ModelConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except ModelProviderError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    latency_ms = round((perf_counter() - started_at) * 1000)
    response = AnalysisResponse(
        analysis_id=analysis_id,
        model_profile=analysis.model_profile,
        provider_model=analysis.provider_model,
        provider_response_id=analysis.provider_response_id,
        latency_ms=latency_ms,
        estimated_cost_usd=analysis.estimated_cost_usd,
        prompt_tokens=analysis.prompt_tokens,
        completion_tokens=analysis.completion_tokens,
        total_tokens=analysis.total_tokens,
        retry_count=analysis.retry_count,
        schema_valid=True,
        cache="miss",
        result=analysis.result,
    )
    logger.info(
        "Analysis completed: analysis_id=%s model_profile=%s provider_model=%s provider_response_id=%s "
        "latency_ms=%s estimated_cost_usd=%s prompt_tokens=%s completion_tokens=%s total_tokens=%s "
        "retry_count=%s schema_valid=%s cache=%s",
        response.analysis_id,
        response.model_profile,
        response.provider_model,
        response.provider_response_id,
        response.latency_ms,
        response.estimated_cost_usd,
        response.prompt_tokens,
        response.completion_tokens,
        response.total_tokens,
        response.retry_count,
        response.schema_valid,
        response.cache,
    )
    record_analysis(response)
    return response


async def _read_validated_image(image: UploadFile) -> bytes:
    if image.content_type not in settings.allowed_image_types:
        raise HTTPException(
            status_code=415,
            detail=(
                "Unsupported image type. Upload a JPEG, PNG, or WebP image."
            ),
        )

    contents = await image.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Image upload is empty.")

    if len(contents) > settings.max_upload_bytes:
        max_mb = settings.max_upload_bytes / (1024 * 1024)
        raise HTTPException(
            status_code=413,
            detail=f"Image is too large. Maximum upload size is {max_mb:g} MB.",
        )

    return contents
