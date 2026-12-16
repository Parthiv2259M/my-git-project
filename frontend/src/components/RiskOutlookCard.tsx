"use client";

import React from "react";
import type { EvaluateResponse } from "@/types/fograil";

interface RiskOutlookCardProps {
  evalResult: EvaluateResponse | null;
}

export function RiskOutlookCard({ evalResult }: RiskOutlookCardProps) {
  const maxBinCount = Math.max(1, ...(evalResult?.histogram.map((b) => b.count) ?? [1]));

  return (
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
  );
}
