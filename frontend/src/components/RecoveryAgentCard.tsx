"use client";

import React from "react";
import type { RecoverResponse } from "@/types/fograil";

interface RecoveryAgentCardProps {
  recoveryResult: RecoverResponse | null;
}

export function RecoveryAgentCard({ recoveryResult }: RecoveryAgentCardProps) {
  return (
    <section className="bg-neutral-900 border border-neutral-800 rounded-xl p-5 space-y-3">
      <div className="flex items-center justify-between">
        <h2 className="text-base font-semibold">RECOVERY AGENT</h2>
        {recoveryResult && <span className="text-xs text-neutral-400">{recoveryResult.agent_mode}</span>}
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
  );
}
