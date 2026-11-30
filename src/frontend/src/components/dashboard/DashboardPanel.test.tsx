import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { cleanup, render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import type { DashboardSummary } from '../../api'
import { DashboardPanel } from './DashboardPanel'

const sampleSummary: DashboardSummary = {
  total_orders: 10,
  orders_by_status: {
    PENDIENTE: 3,
    PLANIFICADO: 2,
    EN_RUTA: 2,
    ENTREGADO: 2,
    NO_ASIGNADO: 0,
    CANCELADO: 1,
  },
  fleet: {
    total_vehicles: 8,
    available_vehicles: 5,
    total_capacity_kg: 12000,
    available_capacity_kg: 7500,
    by_state: { DISPONIBLE: 5, EN_RUTA: 2, MANTENIMIENTO: 1, INACTIVO: 0 },
    by_emission_profile: [{ label: 'Gasolina / Diésel ligero (0,19–0,28 kg/km)', count: 8 }],
  },
  drivers: {
    total_drivers: 12,
    active_drivers: 9,
    available_drivers: 6,
    by_state: { DISPONIBLE: 6, ASIGNADO: 3, DESCANSO: 2, INACTIVO: 1 },
  },
  clients: {
    total_clients: 24,
    active_clients: 20,
    by_district: [
      { district: 'San Juan de Lurigancho', count: 5 },
      { district: 'Santa Anita', count: 3 },
      { district: 'Ate', count: 1 },
    ],
  },
  emissions: {
    estimated_total_kg_co2e: 19.13,
    avg_kg_co2e_per_order: 2.13,
    potential_savings_kg_co2e: 3.44,
    optimization_savings_pct: 18,
    avg_emission_factor_kg_per_km: 0.25,
    estimated_distance_km_per_order: 8.5,
    active_orders_count: 9,
    methodology: 'Estimación operativa basada en pedidos no cancelados.',
    source: 'DEFRA/IPCC 2024 y Guía de Huella de Carbono Perú (MINAM)',
  },
}

function json(data: unknown, status = 200) {
  return { ok: status < 400, status, json: async () => data } as Response
}

beforeEach(() => { vi.restoreAllMocks() })
afterEach(() => { cleanup(); vi.unstubAllGlobals() })

describe('DashboardPanel', () => {
  it('muestra estado de carga y luego renderiza KPIs, barras ARIA y emisiones CO₂', async () => {
    let resolveFetch!: (value: Response) => void
    const pending = new Promise<Response>(resolve => { resolveFetch = resolve })
    const fetchMock = vi.fn(() => pending)
    vi.stubGlobal('fetch', fetchMock)
    const onNavigate = vi.fn()

    render(<DashboardPanel token="tok-1" onNavigate={onNavigate} />)
    expect(screen.getByRole('status')).toHaveTextContent('Cargando indicadores operativos…')

    resolveFetch(json(sampleSummary))

    expect(await screen.findByText('Huella y estimación de emisiones CO₂')).toBeInTheDocument()
    expect(screen.getByText(/4 en curso · 3 pendientes/)).toBeInTheDocument()
    expect(screen.getByText(/7,500 kg libres de 12,000 kg|7\.500 kg libres de 12\.000 kg/)).toBeInTheDocument()
    expect(screen.getByText(/6 disponibles para asignar/)).toBeInTheDocument()
    expect(screen.getByText(/20 activos en operación/)).toBeInTheDocument()

    expect(screen.getByText(/19[.,]13 kg CO₂e/)).toBeInTheDocument()
    expect(screen.getByText(/2[.,]13 kg CO₂e/)).toBeInTheDocument()
    expect(screen.getByText(/3[.,]44 kg CO₂e/)).toBeInTheDocument()
    expect(screen.getByText(/DEFRA\/IPCC 2024/)).toBeInTheDocument()

    const bars = screen.getAllByRole('progressbar')
    expect(bars.length).toBe(9)
    expect(screen.getByRole('progressbar', { name: /San Juan de Lurigancho: 5/ })).toHaveAttribute('aria-valuenow', '5')

    await userEvent.click(screen.getByRole('button', { name: /Ver flota/ }))
    expect(onNavigate).toHaveBeenCalledWith('Vehículos')
    expect(fetchMock).toHaveBeenCalledWith('/api/v1/dashboard/summary', expect.objectContaining({ cache: 'no-cache' }))
  })

  it('muestra estados vacíos limpios cuando no hay pedidos ni distritos', async () => {
    const empty: DashboardSummary = {
      ...sampleSummary,
      total_orders: 0,
      orders_by_status: { PENDIENTE: 0, PLANIFICADO: 0, EN_RUTA: 0, ENTREGADO: 0, NO_ASIGNADO: 0, CANCELADO: 0 },
      clients: { total_clients: 0, active_clients: 0, by_district: [] },
      emissions: {
        ...sampleSummary.emissions,
        estimated_total_kg_co2e: 0,
        avg_kg_co2e_per_order: 0,
        potential_savings_kg_co2e: 0,
        active_orders_count: 0,
      },
    }
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(json(empty)))

    render(<DashboardPanel token="tok-1" onNavigate={vi.fn()} />)
    expect(await screen.findByText('Aún no hay pedidos registrados para graficar.')).toBeInTheDocument()
    expect(screen.getByText('Sin distritos identificados aún en direcciones de entrega o preferencias.')).toBeInTheDocument()
  })

  it('muestra un error recuperable y permite reintentar', async () => {
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(json({ detail: 'Servicio temporalmente no disponible' }, 503))
      .mockResolvedValueOnce(json(sampleSummary))
    vi.stubGlobal('fetch', fetchMock)

    render(<DashboardPanel token="tok-1" onNavigate={vi.fn()} />)
    expect(await screen.findByRole('alert')).toHaveTextContent('Servicio temporalmente no disponible')

    await userEvent.click(screen.getByRole('button', { name: 'Reintentar' }))
    expect(await screen.findByText('Huella y estimación de emisiones CO₂')).toBeInTheDocument()
    expect(fetchMock).toHaveBeenCalledTimes(2)
  })
})
