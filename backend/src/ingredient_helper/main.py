from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from ingredient_helper.schemas import AnalysisResponse, AnalysisResult, HealthResponse, Ingredient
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

    result = AnalysisResult(
        ingredient=Ingredient(
            english_name="Image received",
            native_name=None,
            pinyin=None,
            category="pending model analysis",
            region_or_cuisine=None,
        ),
        explanation=(
            "The backend accepted this image and returned a schema-valid placeholder result. "
            "Ingredient identification will run after the first model profile is connected."
        ),
        common_uses=[
            "Confirm that the upload reached the backend.",
            "Confirm that the result view handles structured analysis fields.",
        ],
        recipe_ideas=[
            "Add the first OpenRouter model profile.",
            "Validate the model output into this response shape.",
            "Replace this placeholder with the model result.",
        ],
        beginner_recommendation="Use a clear, well-lit ingredient photo for the next model-call slice.",
        warnings_or_uncertainties=[
            f"No model has inspected this {len(image_bytes)} byte image yet.",
        ],
    )

    latency_ms = round((perf_counter() - started_at) * 1000)
    return AnalysisResponse(
        analysis_id=str(uuid4()),
        model_profile="stub-upload-validation",
        latency_ms=latency_ms,
        estimated_cost_usd=0.0,
        schema_valid=True,
        cache="miss",
        result=result,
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
