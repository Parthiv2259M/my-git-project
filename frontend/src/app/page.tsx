"use client";

import React, { useCallback, useEffect, useState } from "react";
import { HistoryDrawerCard } from "@/components/HistoryDrawerCard";
import { RecoveryAgentCard } from "@/components/RecoveryAgentCard";
import { RiskOutlookCard } from "@/components/RiskOutlookCard";
import { SimulationForm } from "@/components/SimulationForm";
import { fetchLiveWeather, fetchSimulationHistory, simulateAndRecover } from "@/lib/api";
import type {
  EvaluateResponse,
  HistoryItem,
  RecoverResponse,
  SimulationParams,
} from "@/types/fograil";

const INITIAL_PARAMS: SimulationParams = {
  junction: "CNB",
  remainingDistanceKm: 120,
  remainingTimeMins: 90,
  transferBufferMins: 35,
  stationComplexity: "large",
  accessibility: "none",
  minBackupDelay: 15,
  fogVisibility: 200,
  leg1Delay: 30,
};

export default function FogRailGuardPage() {
  const [params, setParams] = useState<SimulationParams>(INITIAL_PARAMS);
  const [evalResult, setEvalResult] = useState<EvaluateResponse | null>(null);
  const [recoveryResult, setRecoveryResult] = useState<RecoverResponse | null>(null);
  const [history, setHistory] = useState<HistoryItem[]>([]);
  const [weatherNote, setWeatherNote] = useState<string>("");
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string>("");

  const refreshHistory = useCallback(async () => {
    try {
      const items = await fetchSimulationHistory(8);
      setHistory(items);
    } catch {
      // Non-blocking history load
    }
  }, []);

  useEffect(() => {
    refreshHistory();
  }, [refreshHistory]);

  function handleParamChange<K extends keyof SimulationParams>(key: K, value: SimulationParams[K]) {
    setParams((prev) => ({ ...prev, [key]: value }));
  }

  async function handleFetchWeather() {
    setErrorMsg("");
    try {
      const data = await fetchLiveWeather(params.junction);
      const vis = Number(data.visibility_meters ?? 200);
      setParams((prev) => ({
        ...prev,
        fogVisibility: Math.max(0, Math.min(1000, Math.round(vis))),
      }));
      setWeatherNote(`${data.station_name} (${data.junction}): ${vis}m via ${data.source}`);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Failed to load weather");
    }
  }

  async function handleSimulate(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    setErrorMsg("");
    try {
      const { evalData, recData } = await simulateAndRecover(params);
      setEvalResult(evalData);
      setRecoveryResult(recData);
      await refreshHistory();
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Simulation failed");
    } finally {
      setLoading(false);
    }
  }

  function handleRestoreHistory(item: HistoryItem) {
    const req = item.request || {};
    setParams((prev) => ({
      ...prev,
      junction: String(req.junction ?? item.junction ?? prev.junction),
      remainingDistanceKm: Number(req.remaining_distance_km ?? prev.remainingDistanceKm),
      remainingTimeMins: Number(req.remaining_time_mins ?? prev.remainingTimeMins),
      transferBufferMins: Number(req.transfer_buffer_mins ?? prev.transferBufferMins),
      stationComplexity: String(req.station_complexity ?? prev.stationComplexity),
      accessibility: String(req.accessibility ?? prev.accessibility),
      fogVisibility: Number(req.fog_visibility_meters ?? prev.fogVisibility),
      leg1Delay: Number(req.leg1_delay_mins ?? prev.leg1Delay),
    }));
    setEvalResult(item.result ?? null);
    setRecoveryResult(item.recovery?.plan ?? null);
  }

  return (
    <main className="min-h-screen bg-neutral-950 text-neutral-100 p-6 md:p-10">
      <div className="max-w-6xl mx-auto space-y-6">
        <header className="flex flex-wrap items-center justify-between gap-4 border-b border-neutral-800 pb-4">
          <div>
            <p className="text-xs uppercase tracking-widest text-amber-400">
              Winter Rail Connection Protector
            </p>
            <h1 className="text-2xl md:text-3xl font-bold">FogRail Guard</h1>
          </div>
          <button
            type="button"
            onClick={handleFetchWeather}
            className="px-4 py-2 rounded-lg bg-neutral-800 hover:bg-neutral-700 text-sm font-medium border border-neutral-700"
          >
            Use Live Open-Meteo Visibility
          </button>
        </header>

        {weatherNote && (
          <p className="text-xs text-sky-300 bg-sky-950/40 border border-sky-800/60 rounded-lg px-3 py-2">
            {weatherNote}
          </p>
        )}

        {errorMsg && (
          <div
            role="alert"
            className="text-sm text-rose-300 bg-rose-950/50 border border-rose-800 rounded-lg p-3"
          >
            {errorMsg}
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <SimulationForm
            params={params}
            loading={loading}
            onChange={handleParamChange}
            onSubmit={handleSimulate}
          />

          <div className="lg:col-span-6 space-y-6">
            <RiskOutlookCard evalResult={evalResult} />
            <RecoveryAgentCard recoveryResult={recoveryResult} />
          </div>
        </div>

        <HistoryDrawerCard items={history} onSelect={handleRestoreHistory} />
      </div>
    </main>
  );
}
