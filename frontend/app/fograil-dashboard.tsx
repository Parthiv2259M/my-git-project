'use client'

import { useState, type CSSProperties } from 'react'
import {
  ArrowDownRight,
  ArrowRight,
  Bell,
  ChevronRight,
  CircleHelp,
  Clock3,
  CloudFog,
  Compass,
  Gauge,
  LoaderCircle,
  MapPin,
  Menu,
  ShieldCheck,
  TrainFront,
  WandSparkles,
} from 'lucide-react'
import {
  evaluateConnection,
  fetchLiveVisibility,
  FogRailApiError,
  triggerRecoveryAgent,
  type EvaluateResponse,
  type RecoveryPlan,
} from '../src/services/fogRailApi'

function SectionHeading({
  icon: Icon,
  eyebrow,
  title,
}: {
  icon: typeof TrainFront
  eyebrow: string
  title: string
}) {
  return (
    <div className="mb-5 flex items-start gap-3">
      <span className="flex size-10 shrink-0 items-center justify-center rounded-xl bg-secondary text-primary">
        <Icon className="size-5" />
      </span>
      <div>
        <p className="text-xs font-semibold uppercase tracking-[0.13em] text-muted-foreground">{eyebrow}</p>
        <h2 className="mt-1 text-lg font-semibold tracking-tight">{title}</h2>
      </div>
    </div>
  )
}

function TripInputCard({
  junction,
  setJunction,
  distance,
  setDistance,
  remainingTime,
  setRemainingTime,
  buffer,
  setBuffer,
  stationComplexity,
  setStationComplexity,
  accessibility,
  setAccessibility,
  onUseLiveWeather,
  isWeatherLoading,
  minDepartureDelay,
  setMinDepartureDelay,
}: {
  junction: string
  setJunction: (value: string) => void
  distance: number
  setDistance: (value: number) => void
  remainingTime: number
  setRemainingTime: (value: number) => void
  buffer: number
  setBuffer: (value: number) => void
  stationComplexity: string
  setStationComplexity: (value: string) => void
  accessibility: string
  setAccessibility: (value: string) => void
  onUseLiveWeather: () => void
  isWeatherLoading: boolean
  minDepartureDelay: number
  setMinDepartureDelay: (value: number) => void
}) {
  return (
    <section className="rounded-2xl border bg-card p-5 shadow-sm sm:p-6" aria-labelledby="trip-title">
      <SectionHeading icon={TrainFront} eyebrow="Your journey" title="Trip details" />
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="field-label sm:col-span-2">
          Junction station
          <select
            className="field-input"
            value={junction}
            onChange={(event) => setJunction(event.target.value)}
            aria-label="Junction station"
          >
            <option value="NDLS">NDLS · New Delhi</option>
            <option value="CNB">CNB · Kanpur Central</option>
            <option value="PRYJ">PRYJ · Prayagraj Junction</option>
            <option value="DDU">DDU · Deen Dayal Upadhyaya Junction</option>
            <option value="ADI">ADI · Ahmedabad Junction</option>
            <option value="BRC">BRC · Vadodara Junction</option>
          </select>
        </label>
        <div className="sm:col-span-2">
          <button
            type="button"
            onClick={onUseLiveWeather}
            disabled={isWeatherLoading}
            className="inline-flex w-full items-center justify-center gap-2 rounded-xl border px-4 py-2.5 text-sm font-semibold transition hover:bg-secondary disabled:cursor-wait disabled:opacity-60 sm:w-auto"
          >
            {isWeatherLoading ? <LoaderCircle className="size-4 animate-spin" /> : <CloudFog className="size-4" />}
            Use Live Open-Meteo Visibility
          </button>
          <p className="mt-1.5 text-xs text-muted-foreground">
            Current visibility from Open-Meteo; values above 1,000 m use the model&apos;s clear-weather threshold.
          </p>
        </div>
        <label className="field-label">
          Remaining distance <span className="text-muted-foreground">(km)</span>
          <input
            className="field-input"
            type="number"
            min="0"
            value={distance}
            onChange={(event) => setDistance(Number(event.target.value))}
            aria-label="Remaining distance in kilometers"
          />
        </label>
        <label className="field-label">
          Remaining time <span className="text-muted-foreground">(mins)</span>
          <input
            className="field-input"
            type="number"
            min="0"
            value={remainingTime}
            onChange={(event) => setRemainingTime(Number(event.target.value))}
            aria-label="Remaining time in minutes"
          />
        </label>
        <label className="field-label">
          Transfer buffer <span className="text-muted-foreground">(mins)</span>
          <input
            className="field-input"
            type="number"
            min="0"
            value={buffer}
            onChange={(event) => setBuffer(Number(event.target.value))}
            aria-label="Transfer buffer in minutes"
          />
        </label>
        <label className="field-label">
          Station complexity
          <select
            className="field-input"
            value={stationComplexity}
            onChange={(event) => setStationComplexity(event.target.value)}
            aria-label="Station complexity"
          >
            <option value="small">Small</option>
            <option value="medium">Medium</option>
            <option value="large">Large</option>
            <option value="mega">Mega</option>
          </select>
        </label>
        <label className="field-label">
          Accessibility
          <select
            className="field-input"
            value={accessibility}
            onChange={(event) => setAccessibility(event.target.value)}
            aria-label="Accessibility need"
          >
            <option value="none">None</option>
            <option value="wheelchair">Wheelchair</option>
            <option value="mobility">Mobility assistance</option>
            <option value="visual">Visual assistance</option>
            <option value="hearing">Hearing assistance</option>
            <option value="elderly">Elderly passenger</option>
            <option value="assisted">Other assistance</option>
          </select>
        </label>
        <label className="field-label">
          Minimum backup-train delay <span className="text-muted-foreground">(mins)</span>
          <input
            className="field-input"
            type="number"
            min="0"
            step="1"
            value={minDepartureDelay}
            onChange={(event) => setMinDepartureDelay(Math.max(0, Math.trunc(Number(event.target.value))))}
            aria-label="Minimum backup train departure delay in minutes"
          />
        </label>
      </div>
    </section>
  )
}

function SimulatorBar({
  visibility,
  setVisibility,
  delay,
  setDelay,
  onSimulate,
  isLoading,
}: {
  visibility: number
  setVisibility: (value: number) => void
  delay: number
  setDelay: (value: number) => void
  onSimulate: () => void
  isLoading: boolean
}) {
  return (
    <section className="rounded-2xl border bg-card p-5 shadow-sm sm:p-6" aria-labelledby="sim-title">
      <SectionHeading icon={CloudFog} eyebrow="Live conditions" title="Fog & delay simulator" />
      <div className="grid gap-6 lg:grid-cols-2">
        <label className="block">
          <span className="flex items-center justify-between gap-2 text-sm font-semibold">
            <span className="flex items-center gap-2">
              <CloudFog className="size-4 text-muted-foreground" />
              Fog visibility
            </span>
            <span className="rounded-md bg-secondary px-2 py-1 font-mono text-xs font-semibold">{visibility} m</span>
          </span>
          <input
            className="mt-4 w-full accent-primary"
            type="range"
            min="0"
            max="1000"
            step="10"
            value={visibility}
            onChange={(event) => setVisibility(Number(event.target.value))}
            aria-label="Fog visibility in meters"
          />
          <span className="mt-1 flex justify-between text-xs text-muted-foreground">
            <span>0 m · Dense fog</span>
            <span>1,000 m · Clear</span>
          </span>
        </label>
        <label className="block">
          <span className="flex items-center justify-between gap-2 text-sm font-semibold">
            <span className="flex items-center gap-2">
              <Clock3 className="size-4 text-muted-foreground" />
              Leg 1 delay
            </span>
            <span className="rounded-md bg-secondary px-2 py-1 font-mono text-xs font-semibold">{delay} min</span>
          </span>
          <input
            className="mt-4 w-full accent-primary"
            type="range"
            min="0"
            max="180"
            step="5"
            value={delay}
            onChange={(event) => setDelay(Number(event.target.value))}
            aria-label="Leg 1 delay in minutes"
          />
          <span className="mt-1 flex justify-between text-xs text-muted-foreground">
            <span>On time</span>
            <span>180 min</span>
          </span>
        </label>
      </div>
      <div className="mt-6 flex flex-col items-start justify-between gap-3 border-t pt-5 sm:flex-row sm:items-center">
        <p className="flex items-center gap-2 text-xs text-muted-foreground">
          <WandSparkles className="size-4" />
          Test how winter conditions affect your connection
        </p>
        <button
          onClick={onSimulate}
          disabled={isLoading}
          className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-primary px-5 py-3 text-sm font-semibold text-primary-foreground transition hover:opacity-90 disabled:cursor-wait disabled:opacity-60 sm:w-auto"
        >
          <WandSparkles className="size-4" />
          {isLoading ? 'Calculating plan…' : 'Simulate disruption'}
        </button>
      </div>
    </section>
  )
}

function formatMinutes(minutes: number) {
  const hours = Math.floor(minutes / 60)
  const remainder = Math.round(minutes % 60)
  return hours > 0 ? `${hours}h ${remainder}m` : `${remainder} min`
}

function RiskCard({ evaluation }: { evaluation: EvaluateResponse | null }) {
  const risk = evaluation?.miss_probability ?? 0
  const confidence = evaluation ? Math.round(evaluation.confidence * 100) : 0
  const riskLevel = evaluation?.risk_level
  const riskLabel = riskLevel ? `${riskLevel[0].toUpperCase()}${riskLevel.slice(1)}` : 'Awaiting evaluation'

  return (
    <section className="overflow-hidden rounded-2xl border bg-card shadow-sm" aria-labelledby="risk-title">
      <div className="flex items-start justify-between p-5 pb-2 sm:p-6 sm:pb-2">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.13em] text-muted-foreground">Connection outlook</p>
          <h2 id="risk-title" className="mt-1 text-lg font-semibold tracking-tight">Miss risk</h2>
        </div>
        <span
          className={`rounded-full px-3 py-1 text-xs font-semibold ${
            riskLevel === 'low' ? 'bg-secondary text-primary' : 'bg-signal/15 text-signal-foreground'
          }`}
        >
          {riskLabel}
        </span>
      </div>
      <div className="flex items-center gap-5 px-5 py-4 sm:gap-6 sm:px-6">
        <div
          className="risk-gauge"
          style={{ '--risk': `${risk}%` } as CSSProperties}
          role="img"
          aria-label={`${risk}% connection miss risk`}
        >
          <div className="risk-gauge-inner">
            <span className="font-mono text-3xl font-bold tracking-tight">
              {evaluation ? `${risk}%` : '—'}
            </span>
            <span className="mt-1 text-[10px] font-semibold uppercase tracking-widest text-muted-foreground">
              Miss risk
            </span>
          </div>
        </div>
        <div className="min-w-0 flex-1">
          <p className="text-sm font-semibold">
            {!evaluation
              ? 'Run a simulation to evaluate your connection'
              : riskLevel === 'low'
                ? 'Connection looks good'
                : riskLevel === 'moderate'
                  ? 'Keep a backup in mind'
                  : 'Act now to protect your trip'}
          </p>
          <p className="mt-1.5 text-xs leading-relaxed text-muted-foreground">
            {!evaluation
              ? 'Risk and confidence will be calculated by the FogRail API.'
              : `The API estimates a ${risk}% chance of missing this transfer.`}
          </p>
          <div className="mt-4 flex items-center gap-2">
            <Gauge className="size-4 text-muted-foreground" />
            <span className="text-xs text-muted-foreground">Confidence</span>
            <span className="ml-auto font-mono text-sm font-semibold">{evaluation ? `${confidence}%` : '—'}</span>
          </div>
          <div className="mt-2 h-1.5 overflow-hidden rounded-full bg-secondary">
            <div className="h-full rounded-full bg-primary transition-all" style={{ width: `${confidence}%` }} />
          </div>
        </div>
      </div>
      <div className="grid grid-cols-3 border-t bg-secondary/50">
        <div className="border-r p-3 sm:px-4">
          <span className="text-xs text-muted-foreground">Effective buffer</span>
          <p className="mt-1 font-mono text-sm font-semibold">
            {evaluation ? formatMinutes(evaluation.transfer_buffer_effective_mins) : '—'}
          </p>
        </div>
        <div className="border-r p-3 sm:px-4">
          <span className="text-xs text-muted-foreground">Projected delay</span>
          <p className="mt-1 flex items-center gap-1 font-mono text-sm font-semibold">
            {evaluation && <ArrowDownRight className="size-4 text-signal-foreground" />}
            {evaluation ? formatMinutes(evaluation.projected_delay_mins) : '—'}
          </p>
        </div>
        <div className="p-3 sm:px-4">
          <span className="text-xs text-muted-foreground">Deterministic</span>
          <p className="mt-1 font-mono text-sm font-semibold">
            {evaluation ? formatMinutes(evaluation.deterministic_delay_mins) : '—'}
          </p>
        </div>
      </div>
      <div className="border-t p-4 sm:px-6">
        <div className="flex items-center justify-between gap-3">
          <h3 className="text-sm font-semibold">P50 vs P90 delay</h3>
          <span className="text-[10px] uppercase tracking-wider text-muted-foreground">Monte Carlo · 10 bins</span>
        </div>
        <div className="mt-2 flex gap-4 text-xs">
          <span className="text-muted-foreground">
            P50 <strong className="ml-1 font-mono text-foreground">{evaluation ? formatMinutes(evaluation.p50_delay_mins) : '—'}</strong>
          </span>
          <span className="text-muted-foreground">
            P90 <strong className="ml-1 font-mono text-foreground">{evaluation ? formatMinutes(evaluation.p90_delay_mins) : '—'}</strong>
          </span>
        </div>
        <div
          className="mt-3 flex h-12 items-end gap-1"
          role="img"
          aria-label={evaluation ? `Monte Carlo delay distribution: ${evaluation.histogram.join(', ')} trials across ten bins` : 'Monte Carlo delay distribution not available'}
        >
          {(evaluation?.histogram ?? Array(10).fill(0)).map((count, index) => {
            const maximum = Math.max(...(evaluation?.histogram ?? [1]))
            const height = count === 0 ? 2 : Math.max(8, (count / maximum) * 100)
            return (
              <div
                key={index}
                title={`Bin ${index + 1}: ${count} trials`}
                className={`min-w-0 flex-1 rounded-t-sm ${evaluation ? 'bg-primary/75' : 'bg-secondary'}`}
                style={{ height: `${height}%` }}
              />
            )
          })}
        </div>
      </div>
    </section>
  )
}

function RecoveryPanel({ plan }: { plan: RecoveryPlan | null }) {
  return (
    <section className="rounded-2xl border bg-card p-5 shadow-sm sm:p-6" aria-labelledby="recovery-title">
      <SectionHeading icon={Compass} eyebrow="Recovery agent" title="Your backup plan" />
      {plan ? (
        <>
          <p className="-mt-2 mb-4 text-sm leading-relaxed text-muted-foreground">{plan.alert_message}</p>
          <ol className="flex flex-col gap-3">
            {plan.steps.map((item, index) => (
              <li
                key={`${item.order ?? index}-${item.action ?? 'step'}`}
                className="relative flex gap-3 rounded-xl border p-3.5 sm:p-4"
              >
                <span className="flex size-8 shrink-0 items-center justify-center rounded-full bg-secondary font-mono text-xs font-bold text-primary">
                  {item.order ?? index + 1}
                </span>
                <div className="min-w-0 flex-1">
                  <h3 className="text-sm font-semibold">{item.action?.replaceAll('_', ' ') ?? 'Recovery step'}</h3>
                  {item.detail && <p className="mt-1 text-xs leading-relaxed text-muted-foreground">{item.detail}</p>}
                </div>
                <ChevronRight className="mt-1 size-4 shrink-0 text-muted-foreground" />
              </li>
            ))}
          </ol>
          {plan.backup_trains.length > 0 && (
            <div className="mt-4">
              <h3 className="mb-2 text-sm font-semibold">Backup trains</h3>
              <ul className="flex flex-col gap-2">
                {plan.backup_trains.map((train) => (
                  <li
                    key={train.train_id}
                    className="flex items-center justify-between gap-3 rounded-xl border p-3 text-xs"
                  >
                    <span className="flex items-center gap-2 font-semibold">
                      <TrainFront className="size-4 text-muted-foreground" />
                      {train.train_id} · Platform {train.platform}
                    </span>
                    <span className="text-muted-foreground">
                      +{train.departure_delay_mins} min · {train.operator}
                    </span>
                  </li>
                ))}
              </ul>
            </div>
          )}
          {plan.transfer_guide.instructions && (
            <div className="mt-4 rounded-xl bg-secondary/60 p-4">
              <h3 className="mb-2 flex items-center gap-2 text-sm font-semibold">
                <Bell className="size-4" />
                Transfer guidance
              </h3>
              <p className="text-xs leading-relaxed text-muted-foreground">{plan.transfer_guide.instructions}</p>
            </div>
          )}
          <p className="mt-3 text-right text-[10px] text-muted-foreground">Planner: {plan.planner}</p>
          <details className="mt-4 rounded-xl border p-3">
            <summary className="cursor-pointer text-sm font-semibold">Strands Agent Tool Trace</summary>
            {plan.tool_trace.length > 0 ? (
              <ol className="mt-3 flex flex-col gap-3">
                {plan.tool_trace.map((entry, index) => (
                  <li key={`${entry.tool}-${index}`} className="rounded-lg bg-secondary/60 p-3 text-xs">
                    <h3 className="font-semibold">{entry.tool}</h3>
                    <p className="mt-1 text-muted-foreground">
                      Inputs: <code>{JSON.stringify(entry.inputs)}</code>
                    </p>
                    <p className="mt-1 leading-relaxed text-muted-foreground">
                      Output: {entry.output_summary}
                    </p>
                  </li>
                ))}
              </ol>
            ) : (
              <p className="mt-2 text-xs text-muted-foreground">No agent tools were called for this plan.</p>
            )}
          </details>
        </>
      ) : (
        <p className="-mt-2 text-sm leading-relaxed text-muted-foreground">
          Run a simulation to receive recovery steps, backup trains, and transfer guidance.
        </p>
      )}
    </section>
  )
}

export default function FogRailDashboard() {
  const [visibility, setVisibility] = useState(280)
  const [delay, setDelay] = useState(45)
  const [distance, setDistance] = useState(120)
  const [remainingTime, setRemainingTime] = useState(90)
  const [buffer, setBuffer] = useState(50)
  const [junction, setJunction] = useState('CNB')
  const [stationComplexity, setStationComplexity] = useState('medium')
  const [accessibility, setAccessibility] = useState('none')
  const [minDepartureDelay, setMinDepartureDelay] = useState(0)
  const [evaluation, setEvaluation] = useState<EvaluateResponse | null>(null)
  const [recoveryPlan, setRecoveryPlan] = useState<RecoveryPlan | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [isWeatherLoading, setIsWeatherLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function simulate() {
    setIsLoading(true)
    setError(null)
    setRecoveryPlan(null)

    try {
      const result = await evaluateConnection({
        leg1_delay_mins: delay,
        fog_visibility_meters: visibility,
        remaining_distance_km: distance,
        remaining_time_mins: remainingTime,
        transfer_buffer_mins: buffer,
        station_complexity: stationComplexity,
        accessibility,
        trials: 500,
        seed: 42,
      })
      setEvaluation(result)

      const plan = await triggerRecoveryAgent({
        junction,
        accessibility,
        miss_probability: result.miss_probability,
        risk_level: result.risk_level,
        min_departure_delay: minDepartureDelay,
      })
      setRecoveryPlan(plan)
    } catch (cause) {
      setError(
        cause instanceof FogRailApiError || cause instanceof Error
          ? cause.message
          : 'An unexpected error occurred while contacting FogRail Guard.',
      )
    } finally {
      setIsLoading(false)
    }
  }

  async function useLiveWeather() {
    setIsWeatherLoading(true)
    setError(null)
    try {
      const weather = await fetchLiveVisibility(junction)
      setVisibility(Math.min(1000, Math.max(0, Math.round(weather.visibility_meters / 10) * 10)))
    } catch (cause) {
      setError(
        cause instanceof FogRailApiError || cause instanceof Error
          ? cause.message
          : 'Could not retrieve live visibility from Open-Meteo.',
      )
    } finally {
      setIsWeatherLoading(false)
    }
  }

  return (
    <main className="min-h-screen bg-background text-foreground">
      <header className="border-b bg-card">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-4 py-4 sm:px-6 lg:px-8">
          <a href="#main" className="flex items-center gap-3" aria-label="FogRail Guard home">
            <span className="flex size-10 items-center justify-center rounded-xl bg-primary text-primary-foreground">
              <ShieldCheck className="size-5" />
            </span>
            <span>
              <span className="block text-base font-bold tracking-tight">
                FogRail <span className="text-muted-foreground">Guard</span>
              </span>
              <span className="hidden text-[11px] text-muted-foreground sm:block">WINTER CONNECTION PROTECTOR</span>
            </span>
          </a>
          <div className="hidden items-center gap-2 rounded-full border px-3 py-2 text-xs font-medium text-muted-foreground md:flex">
            <span className="size-2 rounded-full bg-signal" />
            Winter watch active<span className="ml-1 text-border">·</span>North Central Railway
          </div>
          <div className="flex items-center gap-2">
            <button
              aria-label="Help"
              className="hidden size-10 items-center justify-center rounded-lg text-muted-foreground hover:bg-secondary sm:flex"
            >
              <CircleHelp className="size-5" />
            </button>
            <button className="flex items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium">
              <MapPin className="size-4 text-primary" />
              <span className="hidden sm:inline">New Delhi</span>
              <ArrowRight className="size-3.5 rotate-90" />
            </button>
            <button aria-label="Open menu" className="flex size-10 items-center justify-center rounded-lg border sm:hidden">
              <Menu className="size-5" />
            </button>
          </div>
        </div>
      </header>
      <div className="mx-auto max-w-7xl px-4 pb-10 pt-7 sm:px-6 sm:pt-9 lg:px-8">
        <div id="main" className="mb-7 flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
          <div>
            <div className="mb-2 flex items-center gap-2 text-xs font-semibold uppercase tracking-[0.15em] text-muted-foreground">
              <span className="size-1.5 rounded-full bg-signal" />
              Winter operations · 2025–26
            </div>
            <h1 className="text-balance text-2xl font-bold tracking-tight sm:text-3xl">Protect your connection.</h1>
            <p className="mt-2 max-w-2xl text-sm leading-relaxed text-muted-foreground">
              Plan around winter fog delays and stay one step ahead of a missed connection.
            </p>
          </div>
          <div className="flex items-center gap-2 text-xs text-muted-foreground">
            <Clock3 className="size-4" />
            {evaluation ? 'Updated just now' : 'Not evaluated'}
            <span className="mx-1 text-border">·</span>
            <span className="flex items-center gap-1.5">
              <span className={`size-1.5 rounded-full ${isLoading ? 'bg-signal' : 'bg-muted-foreground'}`} />
              {isLoading ? 'Calculating' : 'Ready'}
            </span>
          </div>
        </div>
        {error && (
          <p role="alert" className="mb-5 rounded-xl border border-destructive/30 bg-destructive/10 p-4 text-sm text-destructive">
            {error}
          </p>
        )}
        <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1.5fr)_minmax(330px,0.85fr)]">
          <div className="flex flex-col gap-5">
            <TripInputCard
              junction={junction}
              setJunction={setJunction}
              distance={distance}
              setDistance={setDistance}
              remainingTime={remainingTime}
              setRemainingTime={setRemainingTime}
              buffer={buffer}
              setBuffer={setBuffer}
              stationComplexity={stationComplexity}
              setStationComplexity={setStationComplexity}
              accessibility={accessibility}
              setAccessibility={setAccessibility}
              onUseLiveWeather={useLiveWeather}
              isWeatherLoading={isWeatherLoading}
              minDepartureDelay={minDepartureDelay}
              setMinDepartureDelay={setMinDepartureDelay}
            />
            <SimulatorBar
              visibility={visibility}
              setVisibility={setVisibility}
              delay={delay}
              setDelay={setDelay}
              onSimulate={simulate}
              isLoading={isLoading}
            />
          </div>
          <aside className="flex flex-col gap-5">
            <RiskCard evaluation={evaluation} />
            <RecoveryPanel plan={recoveryPlan} />
          </aside>
        </div>
        <footer className="mt-7 flex flex-col gap-2 border-t pt-4 text-xs leading-relaxed text-muted-foreground sm:flex-row sm:items-center sm:justify-between">
          <p>FogRail Guard provides indicative guidance. Confirm train status with Indian Railways before travel.</p>
          <p className="flex items-center gap-1.5">
            <ShieldCheck className="size-3.5" />
            Your trip details stay on this device
          </p>
        </footer>
      </div>
    </main>
  )
}
