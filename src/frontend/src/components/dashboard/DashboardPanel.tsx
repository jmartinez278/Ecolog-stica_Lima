import { useCallback, useEffect, useState } from 'react'
import { api, type DashboardSummary } from '../../api'
import type { Page } from '../../types'

const ORDER_STATUS_META: { key: string; label: string; tone: 'green' | 'blue' | 'warn' | 'muted' }[] = [
  { key: 'PENDIENTE', label: 'Pendiente', tone: 'green' },
  { key: 'PLANIFICADO', label: 'Planificado', tone: 'blue' },
  { key: 'EN_RUTA', label: 'En ruta', tone: 'blue' },
  { key: 'ENTREGADO', label: 'Entregado', tone: 'green' },
  { key: 'NO_ASIGNADO', label: 'No asignado', tone: 'warn' },
  { key: 'CANCELADO', label: 'Cancelado', tone: 'warn' },
]

const numberFormatter = new Intl.NumberFormat('es-PE', { maximumFractionDigits: 2 })
const intFormatter = new Intl.NumberFormat('es-PE', { maximumFractionDigits: 0 })

function isDashboardSummary(value: unknown): value is DashboardSummary {
  return Boolean(
    value &&
    typeof value === 'object' &&
    'orders_by_status' in value &&
    'fleet' in value &&
    'drivers' in value &&
    'clients' in value &&
    'emissions' in value,
  )
}

export function DashboardPanel({ token, onNavigate }: { token: string; onNavigate: (page: Page) => void }) {
  const [summary, setSummary] = useState<DashboardSummary | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [refreshTick, setRefreshTick] = useState(0)

  const reload = useCallback(() => {
    setRefreshTick(current => current + 1)
  }, [])

  useEffect(() => {
    const controller = new AbortController()
    setLoading(true)
    setError(null)
    api<DashboardSummary>('/dashboard/summary', token, { signal: controller.signal })
      .then(data => {
        if (!isDashboardSummary(data)) {
          setSummary(null)
          setError('No se pudo interpretar el resumen operativo del servidor.')
          return
        }
        setSummary(data)
      })
      .catch(err => {
        if ((err as Error).name === 'AbortError') return
        setError((err as Error).message)
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false)
      })
    return () => controller.abort()
  }, [token, refreshTick])

  if (loading && !summary) {
    return (
      <section className="dashboard-section" aria-label="Indicadores operativos y sostenibilidad">
        <div className="dashboard-header">
          <div>
            <h2>Resumen operativo y sostenibilidad</h2>
            <p className="dashboard-subtitle">Indicadores en vivo de flota, entregas y estimación de emisiones CO₂.</p>
          </div>
        </div>
        <p className="dashboard-loading" role="status">Cargando indicadores operativos…</p>
        <div className="kpi-grid" aria-hidden="true">
          {[0, 1, 2, 3].map(item => <div key={item} className="kpi-card kpi-skeleton" />)}
        </div>
      </section>
    )
  }

  if (error && !summary) {
    return (
      <section className="dashboard-section" aria-label="Indicadores operativos y sostenibilidad">
        <div className="dashboard-header">
          <div>
            <h2>Resumen operativo y sostenibilidad</h2>
            <p className="dashboard-subtitle">Indicadores en vivo de flota, entregas y estimación de emisiones CO₂.</p>
          </div>
        </div>
        <div className="dashboard-error" role="alert">
          <p>{error}</p>
          <button type="button" className="secondary" onClick={reload}>Reintentar</button>
        </div>
      </section>
    )
  }

  if (!summary) return null

  const inProgressOrders = (summary.orders_by_status.PLANIFICADO ?? 0) + (summary.orders_by_status.EN_RUTA ?? 0)
  const pendingOrders = summary.orders_by_status.PENDIENTE ?? 0
  const maxDistrictCount = summary.clients.by_district.reduce((max, item) => Math.max(max, item.count), 0)

  return (
    <section className="dashboard-section" aria-label="Indicadores operativos y sostenibilidad">
      <div className="dashboard-header">
        <div>
          <h2>Resumen operativo y sostenibilidad</h2>
          <p className="dashboard-subtitle">Estado actual de pedidos, flota, equipo y estimación de huella de carbono.</p>
        </div>
        <button type="button" className="dashboard-refresh" onClick={reload} disabled={loading}>
          {loading ? 'Actualizando…' : 'Actualizar'}
        </button>
      </div>

      {error && (
        <div className="dashboard-error" role="alert">
          <p>{error}</p>
          <button type="button" className="secondary" onClick={reload}>Reintentar</button>
        </div>
      )}

      <div className="kpi-grid">
        <article className="kpi-card">
          <span className="kpi-label">Pedidos</span>
          <strong className="kpi-value">{intFormatter.format(summary.total_orders)}</strong>
          <p className="kpi-meta">{intFormatter.format(inProgressOrders)} en curso · {intFormatter.format(pendingOrders)} pendientes</p>
          <button type="button" className="kpi-action" onClick={() => onNavigate('Pedidos')}>Ver pedidos →</button>
        </article>

        <article className="kpi-card">
          <span className="kpi-label">Flota disponible</span>
          <strong className="kpi-value">
            {intFormatter.format(summary.fleet.available_vehicles)}
            <span className="kpi-denom">/{intFormatter.format(summary.fleet.total_vehicles)}</span>
          </strong>
          <p className="kpi-meta">
            {numberFormatter.format(summary.fleet.available_capacity_kg)} kg libres de {numberFormatter.format(summary.fleet.total_capacity_kg)} kg
          </p>
          <button type="button" className="kpi-action" onClick={() => onNavigate('Vehículos')}>Ver flota →</button>
        </article>

        <article className="kpi-card">
          <span className="kpi-label">Conductores activos</span>
          <strong className="kpi-value">
            {intFormatter.format(summary.drivers.active_drivers)}
            <span className="kpi-denom">/{intFormatter.format(summary.drivers.total_drivers)}</span>
          </strong>
          <p className="kpi-meta">{intFormatter.format(summary.drivers.available_drivers)} disponibles para asignar</p>
          <button type="button" className="kpi-action" onClick={() => onNavigate('Conductores')}>Ver equipo →</button>
        </article>

        <article className="kpi-card">
          <span className="kpi-label">Clientes registrados</span>
          <strong className="kpi-value">{intFormatter.format(summary.clients.total_clients)}</strong>
          <p className="kpi-meta">{intFormatter.format(summary.clients.active_clients)} activos en operación</p>
          <button type="button" className="kpi-action" onClick={() => onNavigate('Clientes')}>Ver clientes →</button>
        </article>
      </div>

      <article className="panel emissions-card" aria-labelledby="emissions-heading">
        <div className="emissions-top">
          <div className="emissions-title-row">
            <svg className="emissions-icon" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z" />
              <path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12" />
            </svg>
            <div>
              <h3 id="emissions-heading">Huella y estimación de emisiones CO₂</h3>
              <p className="emissions-lead">
                Cálculo estimado sobre {intFormatter.format(summary.emissions.active_orders_count)} pedidos no cancelados
                ({numberFormatter.format(summary.emissions.estimated_distance_km_per_order)} km/pedido · factor promedio {numberFormatter.format(summary.emissions.avg_emission_factor_kg_per_km)} kg CO₂e/km).
              </p>
            </div>
          </div>
          <span className="edition-tag">ESTIMACIÓN METODOLÓGICA</span>
        </div>

        <div className="emissions-metrics">
          <div className="emissions-stat">
            <span className="emissions-stat-label">Emisiones estimadas</span>
            <strong className="emissions-stat-value">{numberFormatter.format(summary.emissions.estimated_total_kg_co2e)} kg CO₂e</strong>
          </div>
          <div className="emissions-stat">
            <span className="emissions-stat-label">Promedio por pedido</span>
            <strong className="emissions-stat-value">{numberFormatter.format(summary.emissions.avg_kg_co2e_per_order)} kg CO₂e</strong>
          </div>
          <div className="emissions-stat emissions-stat-highlight">
            <span className="emissions-stat-label">Ahorro potencial (-{numberFormatter.format(summary.emissions.optimization_savings_pct)} %)</span>
            <strong className="emissions-stat-value">{numberFormatter.format(summary.emissions.potential_savings_kg_co2e)} kg CO₂e</strong>
          </div>
        </div>

        <p className="emissions-footnote">
          <strong>Fuente:</strong> {summary.emissions.source}. {summary.emissions.methodology}
        </p>
      </article>

      <div className="charts-grid">
        <article className="panel chart-panel" aria-labelledby="orders-chart-heading">
          <div className="panel-heading">
            <h3 id="orders-chart-heading">Pedidos por estado</h3>
            <span className="count-pill">{intFormatter.format(summary.total_orders)}</span>
          </div>
          {summary.total_orders === 0 ? (
            <p className="empty-state">Aún no hay pedidos registrados para graficar.</p>
          ) : (
            <ul className="bar-list">
              {ORDER_STATUS_META.map(({ key, label, tone }) => {
                const count = summary.orders_by_status[key] ?? 0
                const pct = summary.total_orders > 0 ? Math.round((count / summary.total_orders) * 100) : 0
                return (
                  <li key={key} className="bar-row">
                    <div className="bar-row-head">
                      <span>{label}</span>
                      <span className="bar-value">{intFormatter.format(count)} ({pct}%)</span>
                    </div>
                    <div
                      className="bar-track"
                      role="progressbar"
                      aria-label={`${label}: ${count} pedidos (${pct}%)`}
                      aria-valuenow={count}
                      aria-valuemin={0}
                      aria-valuemax={summary.total_orders}
                    >
                      <div className={`bar-fill bar-fill-${tone}`} style={{ width: `${pct}%` }} />
                    </div>
                  </li>
                )
              })}
            </ul>
          )}
        </article>

        <article className="panel chart-panel" aria-labelledby="districts-chart-heading">
          <div className="panel-heading">
            <h3 id="districts-chart-heading">Distribución por distrito</h3>
            <span className="count-pill">{summary.clients.by_district.length}</span>
          </div>
          {summary.clients.by_district.length === 0 ? (
            <p className="empty-state">Sin distritos identificados aún en direcciones de entrega o preferencias.</p>
          ) : (
            <ul className="bar-list">
              {summary.clients.by_district.map(item => {
                const pct = maxDistrictCount > 0 ? Math.round((item.count / maxDistrictCount) * 100) : 0
                return (
                  <li key={item.district} className="bar-row">
                    <div className="bar-row-head">
                      <span>{item.district}</span>
                      <span className="bar-value">{intFormatter.format(item.count)}</span>
                    </div>
                    <div
                      className="bar-track"
                      role="progressbar"
                      aria-label={`${item.district}: ${item.count} registros`}
                      aria-valuenow={item.count}
                      aria-valuemin={0}
                      aria-valuemax={maxDistrictCount}
                    >
                      <div className="bar-fill bar-fill-blue" style={{ width: `${pct}%` }} />
                    </div>
                  </li>
                )
              })}
            </ul>
          )}
        </article>
      </div>
    </section>
  )
}
