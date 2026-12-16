"use client";

import React, { useState } from "react";

interface HistogramBin {
  bin_index: number;
  range_min: number;
  range_max: number;
  count: number;
}

interface EvaluateResponse {
  simulation_id?: number;
  miss_probability: number;
  projected_delay_mins: number;
  deterministic_delay_mins: number;
  p50_delay_mins: number;
  p90_delay_mins: number;
  transfer_buffer_effective_mins: number;
  station_penalty_mins: number;
  accessibility_penalty_mins: number;
  slack_margin_mins: number;
  fog_slowdown_factor: number;
  should_alert: boolean;
  risk_level: string;
  confidence: number;
  trials: number;
  histogram: HistogramBin[];
}

interface BackupTrain {
  train_number: string;
  train_name: string;
  departure_window_mins: number;
  estimated_arrival_slip_mins: number;
  seat_availability: string;
}

interface RecoveryStep {
  action: string;
  title: string;
  detail: string;
}

interface RecoverResponse {
  recovery_id?: number;
  junction: string;
  risk_level: string;
  miss_probability: number;
  primary_action: string;
  alert_message: string;
  steps: RecoveryStep[];
  backup_trains: BackupTrain[];
  transfer_guide: {
    junction: string;
    accessibility_mode: string;
    guidance: string;
    winter_tip: string;
  };
  agent_mode: string;
  decision_trace: string[];
}

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function FogRailGuardPage() {
  const [junction, setJunction] = useState("CNB");
  const [remainingDistanceKm, setRemainingDistanceKm] = useState(120);
  const [remainingTimeMins, setRemainingTimeMins] = useState(90);
  const [transferBufferMins, setTransferBufferMins] = useState(35);
  const [stationComplexity, setStationComplexity] = useState("large");
  const [accessibility, setAccessibility] = useState("none");
  const [minBackupDelay, setMinBackupDelay] = useState(15);
  const [fogVisibility, setFogVisibility] = useState(200);
  const [leg1Delay, setLeg1Delay] = useState(30);

  const [evalResult, setEvalResult] = useState<EvaluateResponse | null>(null);
  const [recoveryResult, setRecoveryResult] = useState<RecoverResponse | null>(null);
  const [weatherNote, setWeatherNote] = useState<string>("");
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string>("");

  async function handleFetchWeather() {
    setErrorMsg("");
    try {
      const res = await fetch(`${API_BASE}/api/live-weather?junction=${encodeURIComponent(junction)}`);
      if (!res.ok) throw new Error(`Weather request failed (${res.status})`);
      const data = await res.json();
      const vis = Number(data.visibility_meters ?? 200);
      setFogVisibility(Math.max(0, Math.min(1000, Math.round(vis))));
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
      const evalRes = await fetch(`${API_BASE}/api/evaluate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          junction,
          leg1_delay_mins: Number(leg1Delay),
          fog_visibility_meters: Number(fogVisibility),
          remaining_distance_km: Number(remainingDistanceKm),
          remaining_time_mins: Number(remainingTimeMins),
          transfer_buffer_mins: Number(transferBufferMins),
          station_complexity: stationComplexity,
          accessibility,
          trials: 500,
          seed: 42,
        }),
      });
      if (!evalRes.ok) {
        throw new Error(`Evaluate failed (${evalRes.status}): ${await evalRes.text()}`);
      }
      const evalData: EvaluateResponse = await evalRes.json();
      setEvalResult(evalData);

      const recRes = await fetch(`${API_BASE}/api/recover`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          junction,
          accessibility,
          miss_probability: evalData.miss_probability,
          risk_level: evalData.risk_level,
          min_departure_delay: Number(minBackupDelay),
          simulation_id: evalData.simulation_id ?? null,
        }),
      });
      if (!recRes.ok) {
        throw new Error(`Recover failed (${recRes.status}): ${await recRes.text()}`);
      }
      const recData: RecoverResponse = await recRes.json();
      setRecoveryResult(recData);
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Simulation failed");
    } finally {
      setLoading(false);
    }
  }

  const maxBinCount = Math.max(1, ...(evalResult?.histogram.map((b) => b.count) ?? [1]));

  return (
    <main className="min-h-screen bg-neutral-950 text-neutral-100 p-6 md:p-10">
      <div className="max-w-6xl mx-auto space-y-6">
        <header className="flex flex-wrap items-center justify-between gap-4 border-b border-neutral-800 pb-4">
          <div>
            <p className="text-xs uppercase tracking-widest text-amber-400">Winter Rail Connection Protector</p>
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
          <div role="alert" className="text-sm text-rose-300 bg-rose-950/50 border border-rose-800 rounded-lg p-3">
            {errorMsg}
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <form
            onSubmit={handleSimulate}
            className="lg:col-span-6 space-y-5 bg-neutral-900 border border-neutral-800 rounded-xl p-5"
          >
            <h2 className="text-base font-semibold">Journey & Transfer Parameters</h2>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label htmlFor="junction" className="block text-xs text-neutral-400 mb-1">
                  Junction station
                </label>
                <select
                  id="junction"
                  value={junction}
                  onChange={(e) => setJunction(e.target.value)}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                >
                  <option value="CNB">CNB — Kanpur Central</option>
                  <option value="NDLS">NDLS — New Delhi</option>
                  <option value="PRYJ">PRYJ — Prayagraj Jn</option>
                  <option value="DDU">DDU — Pt. DD Upadhyaya Jn</option>
                  <option value="ADI">ADI — Ahmedabad Jn</option>
                  <option value="BRC">BRC — Vadodara Jn</option>
                </select>
              </div>

              <div>
                <label htmlFor="station-complexity" className="block text-xs text-neutral-400 mb-1">
                  Station complexity
                </label>
                <select
                  id="station-complexity"
                  value={stationComplexity}
                  onChange={(e) => setStationComplexity(e.target.value)}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                >
                  <option value="small">Small</option>
                  <option value="medium">Medium</option>
                  <option value="large">Large</option>
                  <option value="mega">Mega</option>
                </select>
              </div>

              <div>
                <label htmlFor="remaining-distance" className="block text-xs text-neutral-400 mb-1">
                  Remaining distance (km)
                </label>
                <input
                  id="remaining-distance"
                  type="number"
                  value={remainingDistanceKm}
                  onChange={(e) => setRemainingDistanceKm(Number(e.target.value))}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                />
              </div>

              <div>
                <label htmlFor="remaining-time" className="block text-xs text-neutral-400 mb-1">
                  Remaining time (mins)
                </label>
                <input
                  id="remaining-time"
                  type="number"
                  value={remainingTimeMins}
                  onChange={(e) => setRemainingTimeMins(Number(e.target.value))}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                />
              </div>

              <div>
                <label htmlFor="transfer-buffer" className="block text-xs text-neutral-400 mb-1">
                  Transfer buffer (mins)
                </label>
                <input
                  id="transfer-buffer"
                  type="number"
                  value={transferBufferMins}
                  onChange={(e) => setTransferBufferMins(Number(e.target.value))}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                />
              </div>

              <div>
                <label htmlFor="min-backup-delay" className="block text-xs text-neutral-400 mb-1">
                  Minimum backup-train delay (mins)
                </label>
                <input
                  id="min-backup-delay"
                  type="number"
                  value={minBackupDelay}
                  onChange={(e) => setMinBackupDelay(Number(e.target.value))}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                />
              </div>

              <div className="sm:col-span-2">
                <label htmlFor="accessibility" className="block text-xs text-neutral-400 mb-1">
                  Accessibility
                </label>
                <select
                  id="accessibility"
                  value={accessibility}
                  onChange={(e) => setAccessibility(e.target.value)}
                  className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
                >
                  <option value="none">None</option>
                  <option value="elderly">Elderly</option>
                  <option value="luggage_heavy">Heavy Luggage</option>
                  <option value="wheelchair">Wheelchair</option>
                </select>
              </div>
            </div>

            <div className="border-t border-neutral-800 pt-4 space-y-4">
              <h3 className="text-xs uppercase tracking-wider text-neutral-400">Fog & Delay Simulator</h3>

              <div>
                <div className="flex justify-between text-xs mb-1">
                  <label htmlFor="fog-visibility">Fog visibility</label>
                  <span>{fogVisibility} m</span>
                </div>
                <input
                  id="fog-visibility"
                  type="range"
                  min={0}
                  max={1000}
                  step={10}
                  value={fogVisibility}
                  onChange={(e) => setFogVisibility(Number(e.target.value))}
                  className="w-full"
                />
              </div>

              <div>
                <div className="flex justify-between text-xs mb-1">
                  <label htmlFor="leg1-delay">Leg 1 delay</label>
                  <span>{leg1Delay} min</span>
                </div>
                <input
                  id="leg1-delay"
                  type="range"
                  min={0}
                  max={180}
                  step={5}
                  value={leg1Delay}
                  onChange={(e) => setLeg1Delay(Number(e.target.value))}
                  className="w-full"
                />
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full py-2.5 px-4 rounded-lg bg-amber-500 hover:bg-amber-400 text-neutral-950 font-semibold text-sm disabled:opacity-50"
              >
                {loading ? "Evaluating..." : "Simulate disruption"}
              </button>
            </div>
          </form>

          <div className="lg:col-span-6 space-y-6">
            <section className="bg-neutral-900 border border-neutral-800 rounded-xl p-5 space-y-4">
              <div className="flex items-center justify-between">
                <h2 className="text-base font-semibold">MISS RISK OUTLOOK</h2>
                <span className="text-xs px-2.5 py-1 rounded-full bg-neutral-800 border border-neutral-700 uppercase">
                  {evalResult ? evalResult.risk_level : "Awaiting evaluation"}
                </span>
              </div>

              {!evalResult ? (
                <p className="text-sm text-neutral-400">
                  Run a simulation to evaluate connection miss risk, P50/P90 delay spread, and slack margin.
                </p>
              ) : (
                <>
                  <div className="flex items-baseline justify-between gap-4">
                    <div>
                      <div className="text-4xl font-bold text-amber-400">{evalResult.miss_probability}%</div>
                      <div className="text-xs text-neutral-400">
                        Confidence: {Math.round(evalResult.confidence * 100)}% • Alert:{" "}
                        {evalResult.should_alert ? "Triggered" : "Monitoring"}
                      </div>
                    </div>
                    <div className="text-right text-xs text-neutral-300 space-y-1">
                      <div>Slack margin: {evalResult.slack_margin_mins} min</div>
                      <div>Slowdown: {evalResult.fog_slowdown_factor}x</div>
                    </div>
                  </div>

                  <div className="grid grid-cols-3 gap-2 text-xs bg-neutral-950 p-3 rounded-lg border border-neutral-800">
                    <div>
                      <div className="text-neutral-400">Effective buffer</div>
                      <div className="font-semibold">{evalResult.transfer_buffer_effective_mins} min</div>
                    </div>
                    <div>
                      <div className="text-neutral-400">Projected delay</div>
                      <div className="font-semibold">{evalResult.projected_delay_mins} min</div>
                    </div>
                    <div>
                      <div className="text-neutral-400">Deterministic</div>
                      <div className="font-semibold">{evalResult.deterministic_delay_mins} min</div>
                    </div>
                  </div>

                  <div className="space-y-2">
                    <div className="flex justify-between text-xs text-neutral-400">
                      <span>P50: {evalResult.p50_delay_mins} min</span>
                      <span>P90: {evalResult.p90_delay_mins} min</span>
                    </div>
                    <div className="h-20 flex items-end gap-1 bg-neutral-950 p-2 rounded-lg border border-neutral-800">
                      {evalResult.histogram.map((bin) => {
                        const pct = Math.max(8, Math.round((bin.count / maxBinCount) * 100));
                        return (
                          <div
                            key={bin.bin_index}
                            title={`${bin.range_min}–${bin.range_max}m: ${bin.count} trials`}
                            style={{ height: `${pct}%` }}
                            className="flex-1 bg-amber-500/80 rounded-t-sm"
                          />
                        );
                      })}
                    </div>
                  </div>
                </>
              )}
            </section>

            <section className="bg-neutral-900 border border-neutral-800 rounded-xl p-5 space-y-3">
              <div className="flex items-center justify-between">
                <h2 className="text-base font-semibold">RECOVERY AGENT</h2>
                {recoveryResult && (
                  <span className="text-xs text-neutral-400">{recoveryResult.agent_mode}</span>
                )}
              </div>

              {!recoveryResult ? (
                <p className="text-sm text-neutral-400">
                  Run a simulation to receive recovery steps, backup trains, and transfer guidance.
                </p>
              ) : (
                <>
                  <p className="text-sm text-amber-200 bg-amber-950/30 border border-amber-800/50 rounded-lg p-3">
                    {recoveryResult.alert_message}
                  </p>

                  <div className="space-y-2">
                    {recoveryResult.steps.map((step, idx) => (
                      <div key={idx} className="bg-neutral-950 border border-neutral-800 rounded-lg p-3 text-xs">
                        <div className="font-semibold text-neutral-100">
                          {idx + 1}. {step.title}
                        </div>
                        <div className="text-neutral-400 mt-0.5">{step.detail}</div>
                      </div>
                    ))}
                  </div>

                  <div className="space-y-1.5 pt-1">
                    <div className="text-xs font-medium text-neutral-300">Backup Trains</div>
                    {recoveryResult.backup_trains.map((t) => (
                      <div
                        key={t.train_number}
                        className="flex items-center justify-between text-xs bg-neutral-950 border border-neutral-800 rounded-lg px-3 py-2"
                      >
                        <span>
                          <strong>{t.train_number}</strong> · {t.train_name}
                        </span>
                        <span className="text-neutral-400">+{t.departure_window_mins}m</span>
                      </div>
                    ))}
                  </div>
                </>
              )}
            </section>
          </div>
        </div>
      </div>
    </main>
  );
}