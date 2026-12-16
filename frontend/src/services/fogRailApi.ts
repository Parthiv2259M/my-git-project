export type RiskLevel = 'low' | 'moderate' | 'high' | 'critical'

export interface EvaluateRequest {
  leg1_delay_mins: number
  fog_visibility_meters: number
  remaining_distance_km: number
  remaining_time_mins: number
  transfer_buffer_mins: number
  station_complexity: string | null
  accessibility: string | null
  trials: number
  seed: number | null
}

export interface EvaluateResponse {
  miss_probability: number
  projected_delay_mins: number
  p50_delay_mins: number
  p90_delay_mins: number
  histogram: number[]
  risk_level: RiskLevel
  confidence: number
  deterministic_delay_mins: number
  transfer_buffer_effective_mins: number
  trials: number
}

export interface RecoverRequest {
  junction: string
  accessibility: string
  miss_probability: number
  risk_level: RiskLevel
  min_departure_delay: number
}

export interface RecoveryStep {
  order?: number
  action?: string
  detail?: string
  [key: string]: unknown
}

export interface BackupTrain {
  train_id: string
  departure_delay_mins: number
  platform: string
  operator: string
}

export interface RecoveryPlan {
  alert_message: string
  steps: RecoveryStep[]
  backup_trains: BackupTrain[]
  transfer_guide: Record<string, string>
  planner: string
  tool_trace: ToolTraceEntry[]
}

export interface ToolTraceEntry {
  tool: string
  inputs: Record<string, unknown>
  output_summary: string
}

export interface LiveWeatherResponse {
  junction: string
  visibility_meters: number
  observed_at: string
  source: string
}

interface ApiErrorBody {
  message?: string
  detail?: string
  error?: string
  code?: string
}

export class FogRailApiError extends Error {
  readonly status?: number
  readonly code?: string

  constructor(message: string, options: { status?: number; code?: string; cause?: unknown } = {}) {
    super(message, { cause: options.cause })
    this.name = 'FogRailApiError'
    this.status = options.status
    this.code = options.code
  }
}

const apiBaseUrl = process.env.NEXT_PUBLIC_API_URL?.replace(/\/+$/, '')
const useMockResponses = process.env.NEXT_PUBLIC_USE_MOCK?.trim().toLowerCase() === 'true'

function createMockEvaluation(request: EvaluateRequest): EvaluateResponse {
  const deterministicDelay = Math.max(
    0,
    request.leg1_delay_mins +
      request.remaining_time_mins * Math.max(0, 1000 - request.fog_visibility_meters) * 0.00035,
  )
  const effectiveBuffer = Math.max(
    0,
    request.transfer_buffer_mins -
      (request.station_complexity === 'large' ? 4 : request.station_complexity === 'mega' ? 6 : 2) -
      (request.accessibility === 'wheelchair' ? 8 : 0),
  )
  const missProbability = Math.min(100, Math.max(0, (deterministicDelay - effectiveBuffer + 15) * 2))
  const riskLevel: RiskLevel =
    missProbability < 15 ? 'low' : missProbability < 40 ? 'moderate' : missProbability < 70 ? 'high' : 'critical'

  return {
    miss_probability: Math.round(missProbability * 100) / 100,
    projected_delay_mins: Math.round(deterministicDelay * 100) / 100,
    p50_delay_mins: Math.round(deterministicDelay * 100) / 100,
    p90_delay_mins: Math.round((deterministicDelay + 1.5) * 100) / 100,
    histogram: [15, 30, 45, 70, 90, 90, 70, 45, 30, 15],
    risk_level: riskLevel,
    confidence: 0.85,
    deterministic_delay_mins: Math.round(deterministicDelay * 100) / 100,
    transfer_buffer_effective_mins: Math.round(effectiveBuffer * 100) / 100,
    trials: request.trials,
  }
}

function createMockRecovery(request: RecoverRequest): RecoveryPlan {
  return {
    alert_message: `Recovery plan for ${request.junction} (${request.miss_probability}% miss risk).`,
    steps: [
      {
        order: 1,
        action: request.risk_level === 'high' || request.risk_level === 'critical' ? 'rebook' : 'proceed',
        detail:
          request.risk_level === 'high' || request.risk_level === 'critical'
            ? `Review backup trains at ${request.junction}.`
            : 'Proceed to the scheduled transfer and monitor platform updates.',
      },
    ],
    backup_trains: [],
    transfer_guide: {
      junction: request.junction,
      accessibility: request.accessibility,
      instructions: 'Follow station signage and ask staff for assistance if needed.',
    },
    planner: 'mock',
    tool_trace: [],
  }
}

async function postJson<TResponse>(path: string, body: unknown): Promise<TResponse> {
  if (!apiBaseUrl) {
    throw new FogRailApiError('NEXT_PUBLIC_API_URL is not configured.', { code: 'MISSING_API_URL' })
  }

  let response: Response
  try {
    response = await fetch(`${apiBaseUrl}${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body),
    })
  } catch (cause) {
    throw new FogRailApiError('Could not reach FogRail Guard. Check your connection and try again.', {
      code: 'NETWORK_ERROR',
      cause,
    })
  }

  const responseBody: unknown = await response.json().catch(() => null)
  if (!response.ok) {
    const errorBody = responseBody as ApiErrorBody | null
    throw new FogRailApiError(
      errorBody?.message ?? errorBody?.error ?? `FogRail request failed (${response.status}).`,
      { status: response.status, code: errorBody?.code ?? 'HTTP_ERROR' },
    )
  }

  if (responseBody === null || typeof responseBody !== 'object' || Array.isArray(responseBody)) {
    throw new FogRailApiError('FogRail Guard returned an invalid response.', {
      status: response.status,
      code: 'INVALID_RESPONSE',
    })
  }

  return responseBody as TResponse
}

async function getJson<TResponse>(path: string): Promise<TResponse> {
  if (!apiBaseUrl) {
    throw new FogRailApiError('NEXT_PUBLIC_API_URL is not configured.', { code: 'MISSING_API_URL' })
  }

  let response: Response
  try {
    response = await fetch(`${apiBaseUrl}${path}`, { headers: { Accept: 'application/json' } })
  } catch (cause) {
    throw new FogRailApiError('Could not reach FogRail Guard. Check your connection and try again.', {
      code: 'NETWORK_ERROR',
      cause,
    })
  }

  const responseBody: unknown = await response.json().catch(() => null)
  if (!response.ok) {
    const errorBody = responseBody as ApiErrorBody | null
    throw new FogRailApiError(
      errorBody?.detail ?? errorBody?.message ?? errorBody?.error ?? `FogRail request failed (${response.status}).`,
      { status: response.status, code: errorBody?.code ?? 'HTTP_ERROR' },
    )
  }
  if (responseBody === null || typeof responseBody !== 'object' || Array.isArray(responseBody)) {
    throw new FogRailApiError('FogRail Guard returned an invalid response.', {
      status: response.status,
      code: 'INVALID_RESPONSE',
    })
  }
  return responseBody as TResponse
}

/** Evaluate connection risk with the FastAPI /api/evaluate schema. */
export function evaluateConnection(request: EvaluateRequest): Promise<EvaluateResponse> {
  if (useMockResponses) return Promise.resolve(createMockEvaluation(request))
  return postJson<EvaluateResponse>('/api/evaluate', request)
}

/** Build a recovery plan with the FastAPI /api/recover schema. */
export function triggerRecoveryAgent(request: RecoverRequest): Promise<RecoveryPlan> {
  if (useMockResponses) return Promise.resolve(createMockRecovery(request))
  return postJson<RecoveryPlan>('/api/recover', request)
}

/** Fetch the current Open-Meteo visibility for a supported junction. */
export function fetchLiveVisibility(junction: string): Promise<LiveWeatherResponse> {
  return getJson<LiveWeatherResponse>(`/api/live-weather?junction=${encodeURIComponent(junction)}`)
}
