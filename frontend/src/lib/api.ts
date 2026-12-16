import type {
  EvaluateResponse,
  HistoryItem,
  LiveWeatherResponse,
  RecoverResponse,
  SimulationParams,
} from "@/types/fograil";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function fetchLiveWeather(junction: string): Promise<LiveWeatherResponse> {
  const res = await fetch(`${API_BASE}/api/live-weather?junction=${encodeURIComponent(junction)}`);
  if (!res.ok) {
    throw new Error(`Weather request failed (${res.status})`);
  }
  return res.json();
}

export async function simulateAndRecover(params: SimulationParams): Promise<{
  evalData: EvaluateResponse;
  recData: RecoverResponse;
}> {
  const evalRes = await fetch(`${API_BASE}/api/evaluate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      junction: params.junction,
      leg1_delay_mins: Number(params.leg1Delay),
      fog_visibility_meters: Number(params.fogVisibility),
      remaining_distance_km: Number(params.remainingDistanceKm),
      remaining_time_mins: Number(params.remainingTimeMins),
      transfer_buffer_mins: Number(params.transferBufferMins),
      station_complexity: params.stationComplexity,
      accessibility: params.accessibility,
      trials: 500,
      seed: 42,
    }),
  });
  if (!evalRes.ok) {
    throw new Error(`Evaluate failed (${evalRes.status}): ${await evalRes.text()}`);
  }
  const evalData: EvaluateResponse = await evalRes.json();

  const recRes = await fetch(`${API_BASE}/api/recover`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      junction: params.junction,
      accessibility: params.accessibility,
      miss_probability: evalData.miss_probability,
      risk_level: evalData.risk_level,
      min_departure_delay: Number(params.minBackupDelay),
      simulation_id: evalData.simulation_id ?? null,
    }),
  });
  if (!recRes.ok) {
    throw new Error(`Recover failed (${recRes.status}): ${await recRes.text()}`);
  }
  const recData: RecoverResponse = await recRes.json();

  return { evalData, recData };
}

export async function fetchSimulationHistory(limit = 8): Promise<HistoryItem[]> {
  const res = await fetch(`${API_BASE}/api/history?limit=${limit}`);
  if (!res.ok) {
    throw new Error(`History request failed (${res.status})`);
  }
  const data = await res.json();
  return Array.isArray(data.items) ? data.items : [];
}
