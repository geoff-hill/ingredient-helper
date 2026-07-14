export type HealthResponse = {
  status: string;
  service: string;
  environment: string;
};

export type Ingredient = {
  english_name: string;
  native_name: string;
  pinyin: string;
  category: string;
  region_or_cuisine: string;
};

export type AnalysisResult = {
  ingredient: Ingredient;
  explanation: string;
  common_uses: string[];
  recipe_ideas: string[];
  beginner_recommendation: string;
  warnings_or_uncertainties: string[];
};

export type AnalysisResponse = {
  analysis_id: string;
  model_profile: string;
  provider_model: string;
  provider_response_id: string | null;
  latency_ms: number;
  estimated_cost_usd: number;
  prompt_tokens: number | null;
  completion_tokens: number | null;
  total_tokens: number | null;
  retry_count: number;
  schema_valid: boolean;
  cache: string;
  result: AnalysisResult;
};

const apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function fetchHealth(): Promise<HealthResponse> {
  const response = await fetch(`${apiBaseUrl}/health`);

  if (!response.ok) {
    throw new Error(`Health check failed with status ${response.status}`);
  }

  return response.json() as Promise<HealthResponse>;
}

export async function createAnalysis(image: File): Promise<AnalysisResponse> {
  const body = new FormData();
  body.append("image", image);

  const response = await fetch(`${apiBaseUrl}/analyses`, {
    method: "POST",
    body,
  });

  if (!response.ok) {
    throw new Error(await readErrorMessage(response));
  }

  return response.json() as Promise<AnalysisResponse>;
}

async function readErrorMessage(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === "string") {
      return body.detail;
    }
  } catch {
    // Fall through to the status-based message.
  }

  return `Analysis failed with status ${response.status}`;
}
