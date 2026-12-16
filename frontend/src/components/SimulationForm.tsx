"use client";

import React from "react";
import type { SimulationParams } from "@/types/fograil";

interface SimulationFormProps {
  params: SimulationParams;
  loading: boolean;
  onChange: <K extends keyof SimulationParams>(key: K, value: SimulationParams[K]) => void;
  onSubmit: (e: React.FormEvent<HTMLFormElement>) => void;
}

export function SimulationForm({ params, loading, onChange, onSubmit }: SimulationFormProps) {
  return (
    <form
      onSubmit={onSubmit}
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
            value={params.junction}
            onChange={(e) => onChange("junction", e.target.value)}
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
            value={params.stationComplexity}
            onChange={(e) => onChange("stationComplexity", e.target.value)}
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
            value={params.remainingDistanceKm}
            onChange={(e) => onChange("remainingDistanceKm", Number(e.target.value))}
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
            value={params.remainingTimeMins}
            onChange={(e) => onChange("remainingTimeMins", Number(e.target.value))}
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
            value={params.transferBufferMins}
            onChange={(e) => onChange("transferBufferMins", Number(e.target.value))}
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
            value={params.minBackupDelay}
            onChange={(e) => onChange("minBackupDelay", Number(e.target.value))}
            className="w-full rounded-lg bg-neutral-950 border border-neutral-700 px-3 py-2 text-sm"
          />
        </div>

        <div className="sm:col-span-2">
          <label htmlFor="accessibility" className="block text-xs text-neutral-400 mb-1">
            Accessibility
          </label>
          <select
            id="accessibility"
            value={params.accessibility}
            onChange={(e) => onChange("accessibility", e.target.value)}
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
            <span>{params.fogVisibility} m</span>
          </div>
          <input
            id="fog-visibility"
            type="range"
            min={0}
            max={1000}
            step={10}
            value={params.fogVisibility}
            onChange={(e) => onChange("fogVisibility", Number(e.target.value))}
            className="w-full"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1">
            <label htmlFor="leg1-delay">Leg 1 delay</label>
            <span>{params.leg1Delay} min</span>
          </div>
          <input
            id="leg1-delay"
            type="range"
            min={0}
            max={180}
            step={5}
            value={params.leg1Delay}
            onChange={(e) => onChange("leg1Delay", Number(e.target.value))}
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
  );
}
