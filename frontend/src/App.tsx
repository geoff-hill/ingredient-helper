import { type ChangeEvent, type FormEvent, useEffect, useRef, useState } from "react";

import { createAnalysis, fetchHealth, type AnalysisResponse, type HealthResponse } from "./api";

type HealthState =
  | { status: "loading" }
  | { status: "ready"; health: HealthResponse }
  | { status: "error"; message: string };

type AnalysisState =
  | { status: "idle" }
  | { status: "submitting" }
  | { status: "success"; analysis: AnalysisResponse }
  | { status: "error"; message: string };

export function App() {
  const [healthState, setHealthState] = useState<HealthState>({ status: "loading" });
  const [analysisState, setAnalysisState] = useState<AnalysisState>({ status: "idle" });
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const cameraInputRef = useRef<HTMLInputElement>(null);
  const galleryInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    let isCurrent = true;

    fetchHealth()
      .then((health) => {
        if (isCurrent) {
          setHealthState({ status: "ready", health });
        }
      })
      .catch((error: unknown) => {
        if (isCurrent) {
          setHealthState({
            status: "error",
            message: error instanceof Error ? error.message : "Unable to reach the API",
          });
        }
      });

    return () => {
      isCurrent = false;
    };
  }, []);

  useEffect(() => {
    if (!selectedImage) {
      setPreviewUrl(null);
      return;
    }

    const objectUrl = URL.createObjectURL(selectedImage);
    setPreviewUrl(objectUrl);

    return () => {
      URL.revokeObjectURL(objectUrl);
    };
  }, [selectedImage]);

  async function submitAnalysis(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!selectedImage) {
      setAnalysisState({ status: "error", message: "Choose an image before starting analysis." });
      return;
    }

    setAnalysisState({ status: "submitting" });

    try {
      const analysis = await createAnalysis(selectedImage);
      setAnalysisState({ status: "success", analysis });
    } catch (error: unknown) {
      setAnalysisState({
        status: "error",
        message: error instanceof Error ? error.message : "Analysis failed.",
      });
    }
  }

  function selectImage(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0] ?? null;
    if (!file) {
      return;
    }

    setSelectedImage(file);
    setAnalysisState({ status: "idle" });
    event.target.value = "";
  }

  return (
    <main className="min-h-screen bg-stone-50 text-slate-950">
      <section className="mx-auto flex min-h-screen w-full max-w-md flex-col gap-5 px-4 py-5">
        <header className="flex items-start justify-between gap-4">
          <div>
            <p className="text-sm font-semibold uppercase text-teal-700">Ingredient Helper</p>
            <h1 className="mt-2 text-3xl font-bold leading-tight">Photo analysis</h1>
          </div>
          <ApiStatus healthState={healthState} />
        </header>

        <form className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm" onSubmit={submitAnalysis}>
          <div>
            <p className="text-sm font-semibold text-slate-800">Ingredient image</p>
            <div className="mt-3 grid grid-cols-2 gap-3">
              <button
                className="rounded-md bg-teal-700 px-3 py-3 text-sm font-semibold text-white shadow-sm active:bg-teal-800"
                type="button"
                onClick={() => cameraInputRef.current?.click()}
              >
                Take photo
              </button>
              <button
                className="rounded-md border border-slate-300 bg-white px-3 py-3 text-sm font-semibold text-slate-900 shadow-sm active:bg-slate-50"
                type="button"
                onClick={() => galleryInputRef.current?.click()}
              >
                Choose image
              </button>
            </div>
            <input
              ref={cameraInputRef}
              className="hidden"
              type="file"
              accept="image/jpeg,image/png,image/webp"
              capture="environment"
              aria-label="Take ingredient photo"
              onChange={selectImage}
            />
            <input
              ref={galleryInputRef}
              className="hidden"
              type="file"
              accept="image/jpeg,image/png,image/webp"
              aria-label="Choose ingredient image"
              onChange={selectImage}
            />
          </div>

          {previewUrl ? (
            <figure className="mt-4">
              <img
                className="aspect-[4/3] w-full rounded-md border border-slate-200 object-cover"
                src={previewUrl}
                alt="Selected ingredient"
              />
              <figcaption className="mt-2 truncate text-xs text-slate-500">{selectedImage?.name}</figcaption>
            </figure>
          ) : (
            <div className="mt-4 flex aspect-[4/3] items-center justify-center rounded-md border border-dashed border-slate-300 bg-slate-50 text-sm text-slate-500">
              No image selected
            </div>
          )}

          <button
            className="mt-4 w-full rounded-md bg-slate-950 px-4 py-3 text-sm font-semibold text-white disabled:cursor-not-allowed disabled:bg-slate-400"
            type="submit"
            disabled={!selectedImage || analysisState.status === "submitting"}
          >
            {analysisState.status === "submitting" ? "Analysing..." : "Analyse image"}
          </button>
        </form>

        <AnalysisPanel analysisState={analysisState} />
      </section>
    </main>
  );
}

function ApiStatus({ healthState }: { healthState: HealthState }) {
  if (healthState.status === "ready") {
    return (
      <div className="rounded-md border border-teal-200 bg-white px-3 py-2 text-right shadow-sm">
        <p className="text-xs font-semibold text-teal-800">API</p>
        <p className="text-xs text-slate-600">{healthState.health.status}</p>
      </div>
    );
  }

  if (healthState.status === "error") {
    return (
      <div className="rounded-md border border-rose-200 bg-rose-50 px-3 py-2 text-right">
        <p className="text-xs font-semibold text-rose-800">API</p>
        <p className="max-w-24 truncate text-xs text-rose-700" title={healthState.message}>
          error
        </p>
      </div>
    );
  }

  return (
    <div className="rounded-md border border-slate-200 bg-white px-3 py-2 text-right shadow-sm">
      <p className="text-xs font-semibold text-slate-600">API</p>
      <p className="text-xs text-slate-500">...</p>
    </div>
  );
}

function AnalysisPanel({ analysisState }: { analysisState: AnalysisState }) {
  if (analysisState.status === "idle") {
    return null;
  }

  if (analysisState.status === "submitting") {
    return (
      <section className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
        <p className="text-sm font-semibold text-slate-800">Analysing image...</p>
      </section>
    );
  }

  if (analysisState.status === "error") {
    return (
      <section className="rounded-lg border border-rose-200 bg-rose-50 p-4">
        <p className="text-sm font-semibold text-rose-800">Analysis failed</p>
        <p className="mt-2 text-sm leading-6 text-rose-700">{analysisState.message}</p>
      </section>
    );
  }

  const { analysis } = analysisState;
  const { result } = analysis;

  return (
    <section className="space-y-4 rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
      <div>
        <p className="text-sm font-semibold uppercase text-teal-700">{result.ingredient.category}</p>
        <h2 className="mt-1 text-2xl font-bold leading-tight">{result.ingredient.english_name}</h2>
        <dl className="mt-3 grid grid-cols-2 gap-3 text-sm">
          <MetadataTerm label="Native name" value={result.ingredient.native_name || "Unknown"} />
          <MetadataTerm label="Romanisation" value={result.ingredient.pinyin || "Unknown"} />
          <MetadataTerm label="Cuisine" value={result.ingredient.region_or_cuisine || "Unknown"} />
          <MetadataTerm label="Schema" value={analysis.schema_valid ? "valid" : "invalid"} />
        </dl>
      </div>

      <ResultSection title="Explanation" items={[result.explanation]} />
      <ResultSection title="Common uses" items={result.common_uses} />
      <ResultSection title="Recipe ideas" items={result.recipe_ideas} />
      <ResultSection title="Beginner start" items={[result.beginner_recommendation]} />
      <ResultSection title="Warnings" items={result.warnings_or_uncertainties} tone="warning" />

      <dl className="grid grid-cols-2 gap-3 border-t border-slate-200 pt-4 text-sm">
        <MetadataTerm label="Model" value={analysis.model_profile} />
        <MetadataTerm label="Provider" value={analysis.provider_model} />
        <MetadataTerm label="Response ID" value={analysis.provider_response_id ?? "Unavailable"} />
        <MetadataTerm label="Latency" value={`${analysis.latency_ms} ms`} />
        <MetadataTerm label="Cost" value={`$${analysis.estimated_cost_usd.toFixed(4)}`} />
        <MetadataTerm label="Prompt tokens" value={formatCount(analysis.prompt_tokens)} />
        <MetadataTerm label="Output tokens" value={formatCount(analysis.completion_tokens)} />
        <MetadataTerm label="Total tokens" value={formatCount(analysis.total_tokens)} />
        <MetadataTerm label="Retries" value={analysis.retry_count.toString()} />
        <MetadataTerm label="Cache" value={analysis.cache} />
      </dl>
    </section>
  );
}

function ResultSection({
  title,
  items,
  tone = "default",
}: {
  title: string;
  items: string[];
  tone?: "default" | "warning";
}) {
  return (
    <div>
      <h3 className="text-sm font-semibold text-slate-900">{title}</h3>
      <ul className="mt-2 space-y-2">
        {items.map((item) => (
          <li
            className={
              tone === "warning"
                ? "rounded-md bg-amber-50 px-3 py-2 text-sm leading-6 text-amber-900"
                : "text-sm leading-6 text-slate-700"
            }
            key={item}
          >
            {item}
          </li>
        ))}
      </ul>
    </div>
  );
}

function MetadataTerm({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-xs font-semibold uppercase text-slate-500">{label}</dt>
      <dd className="mt-1 break-words text-sm font-medium text-slate-900">{value}</dd>
    </div>
  );
}

function formatCount(value: number | null) {
  return value === null ? "Unavailable" : value.toLocaleString();
}
