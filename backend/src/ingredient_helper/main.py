from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from ingredient_helper.analysis import (
    ModelConfigurationError,
    ModelProviderError,
    analyze_ingredient_image,
)
from ingredient_helper.schemas import AnalysisResponse, HealthResponse
from ingredient_helper.settings import settings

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
    image_bytes = await _read_validated_image(image)
    content_type = image.content_type or "application/octet-stream"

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
    return AnalysisResponse(
        analysis_id=str(uuid4()),
        model_profile=analysis.model_profile,
        latency_ms=latency_ms,
        estimated_cost_usd=analysis.estimated_cost_usd,
        schema_valid=True,
        cache="miss",
        result=analysis.result,
    )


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
