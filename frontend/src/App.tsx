import { useEffect, useState } from "react";

import { fetchHealth, type HealthResponse } from "./api";

type LoadState =
  | { status: "loading" }
  | { status: "ready"; health: HealthResponse }
  | { status: "error"; message: string };

export function App() {
  const [loadState, setLoadState] = useState<LoadState>({ status: "loading" });

  useEffect(() => {
    let isCurrent = true;

    fetchHealth()
      .then((health) => {
        if (isCurrent) {
          setLoadState({ status: "ready", health });
        }
      })
      .catch((error: unknown) => {
        if (isCurrent) {
          setLoadState({
            status: "error",
            message: error instanceof Error ? error.message : "Unable to reach the API",
          });
        }
      });

    return () => {
      isCurrent = false;
    };
  }, []);

  return (
    <main className="min-h-screen bg-slate-50 text-slate-950">
      <section className="mx-auto flex min-h-screen w-full max-w-md flex-col px-5 py-8">
        <div className="flex flex-1 flex-col justify-center gap-8">
          <header className="space-y-3">
            <p className="text-sm font-semibold uppercase tracking-wide text-emerald-700">
              Ingredient Helper
            </p>
            <h1 className="text-4xl font-bold leading-tight">
              Identify unfamiliar ingredients from a photo.
            </h1>
            <p className="text-base leading-7 text-slate-700">
              Day 1 proves the frontend can talk to the FastAPI backend. Photo analysis comes next.
            </p>
          </header>

          <ApiStatus loadState={loadState} />
        </div>
      </section>
    </main>
  );
}

function ApiStatus({ loadState }: { loadState: LoadState }) {
  if (loadState.status === "loading") {
    return (
      <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
        <p className="text-sm font-medium text-slate-500">Checking API status...</p>
      </div>
    );
  }

  if (loadState.status === "error") {
    return (
      <div className="rounded-lg border border-rose-200 bg-rose-50 p-4">
        <p className="text-sm font-semibold text-rose-800">Backend unavailable</p>
        <p className="mt-2 text-sm text-rose-700">{loadState.message}</p>
      </div>
    );
  }

  return (
    <div className="rounded-lg border border-emerald-200 bg-white p-4 shadow-sm">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm font-semibold text-emerald-800">Backend connected</p>
          <p className="mt-1 text-sm text-slate-600">{loadState.health.service}</p>
        </div>
        <span className="rounded-full bg-emerald-100 px-3 py-1 text-sm font-semibold text-emerald-800">
          {loadState.health.status}
        </span>
      </div>
      <dl className="mt-4 grid grid-cols-2 gap-3 text-sm">
        <div>
          <dt className="text-slate-500">Environment</dt>
          <dd className="mt-1 font-medium text-slate-900">{loadState.health.environment}</dd>
        </div>
        <div>
          <dt className="text-slate-500">API</dt>
          <dd className="mt-1 font-medium text-slate-900">/health</dd>
        </div>
      </dl>
    </div>
  );
}
