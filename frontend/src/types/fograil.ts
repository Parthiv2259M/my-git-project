export interface HistogramBin {
  bin_index: number;
  range_min: number;
  range_max: number;
  count: number;
}

export interface EvaluateResponse {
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

export interface BackupTrain {
  train_number: string;
  train_name: string;
  departure_window_mins: number;
  estimated_arrival_slip_mins: number;
  seat_availability: string;
}

export interface RecoveryStep {
  action: string;
  title: string;
  detail: string;
}

export interface RecoverResponse {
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

export interface SimulationParams {
  junction: string;
  remainingDistanceKm: number;
  remainingTimeMins: number;
  transferBufferMins: number;
  stationComplexity: string;
  accessibility: string;
  minBackupDelay: number;
  fogVisibility: number;
  leg1Delay: number;
}

export interface HistoryItem {
  id: number;
  created_at: string;
  junction: string;
  miss_probability: number;
  risk_level: string;
  request: Record<string, unknown>;
  result: EvaluateResponse;
  recovery: {
    id: number;
    primary_action: string;
    plan: RecoverResponse;
  } | null;
}

export interface LiveWeatherResponse {
  junction: string;
  station_name: string;
  visibility_meters: number;
  source: string;
}
