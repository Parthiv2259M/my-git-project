"use client";

import React from "react";
import type { HistoryItem } from "@/types/fograil";

interface HistoryDrawerCardProps {
  items: HistoryItem[];
  onSelect: (item: HistoryItem) => void;
}

export function HistoryDrawerCard({ items, onSelect }: HistoryDrawerCardProps) {
  if (items.length === 0) return null;

  return (
    <section className="bg-neutral-900 border border-neutral-800 rounded-xl p-5 space-y-3">
      <div className="flex items-center justify-between">
        <h2 className="text-sm font-semibold uppercase tracking-wider text-neutral-300">
          Saved SQLite Runs
        </h2>
        <span className="text-xs text-neutral-500">{items.length} recent</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
        {items.slice(0, 4).map((item) => (
          <button
            key={item.id}
            type="button"
            onClick={() => onSelect(item)}
            className="text-left bg-neutral-950 hover:bg-neutral-800/80 border border-neutral-800 rounded-lg p-3 text-xs space-y-1 transition"
          >
            <div className="flex items-center justify-between font-semibold">
              <span>#{item.id} · {item.junction}</span>
              <span className="text-amber-400">{item.miss_probability}%</span>
            </div>
            <div className="text-neutral-400 uppercase">{item.risk_level}</div>
            <div className="text-neutral-500 truncate">{item.created_at}</div>
          </button>
        ))}
      </div>
    </section>
  );
}
