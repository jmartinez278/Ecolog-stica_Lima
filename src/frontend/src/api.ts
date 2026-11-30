export type Vehicle = {
  vehiculo_id: string
  placa: string
  marca: string
  modelo: string
  capacidad_kg: string
  capacidad_m3: string
  consumo_km_l: string | null
  factor_emision_kg_co2_km: string | null
  estado: string
}

export type Driver = {
  conductor_id: string
  nombres: string
  apellidos: string
  numero_licencia: string
  categoria_licencia: string
  telefono: string | null
  experiencia_anios: number | null
  estado: string
}

export type Order = {
  pedido_id: string
  cliente_id: string
  codigo_pedido: string
  direccion_entrega: string
  referencia_entrega: string | null
  latitud: string
  longitud: string
  peso_kg: string
  volumen_m3: string
  ventana_inicio: string
  ventana_fin: string
  prioridad: 'ALTA' | 'MEDIA' | 'BAJA'
  tipo_producto: string | null
  estado: string
}

export type Client = {
  cliente_id: string
  nombre: string
  telefono: string | null
  email: string | null
  preferencia_entrega: string | null
  restriccion_acceso: string | null
  estado: 'ACTIVO' | 'INACTIVO'
  creado_en: string
}

export type DashboardSummary = {
  total_orders: number
  orders_by_status: Record<string, number>
  fleet: {
    total_vehicles: number
    available_vehicles: number
    total_capacity_kg: number
    available_capacity_kg: number
    by_state: Record<string, number>
    by_emission_profile: { label: string; count: number }[]
  }
  drivers: {
    total_drivers: number
    active_drivers: number
    available_drivers: number
    by_state: Record<string, number>
  }
  clients: {
    total_clients: number
    active_clients: number
    by_district: { district: string; count: number }[]
  }
  emissions: {
    estimated_total_kg_co2e: number
    avg_kg_co2e_per_order: number
    potential_savings_kg_co2e: number
    optimization_savings_pct: number
    avg_emission_factor_kg_per_km: number
    estimated_distance_km_per_order: number
    active_orders_count: number
    methodology: string
    source: string
  }
}

export function orderListPath(state: string): string {
  switch (state) {
    case '': return '/pedidos'
    case 'PENDIENTE': return '/pedidos?estado=PENDIENTE'
    case 'PLANIFICADO': return '/pedidos?estado=PLANIFICADO'
    case 'EN_RUTA': return '/pedidos?estado=EN_RUTA'
    case 'ENTREGADO': return '/pedidos?estado=ENTREGADO'
    case 'CANCELADO': return '/pedidos?estado=CANCELADO'
    case 'NO_ASIGNADO': return '/pedidos?estado=NO_ASIGNADO'
    default: throw new Error('Estado de pedido inválido')
  }
}

// Sprint 4 (resiliencia): mensajes uniformes en los tres motores; Chromium, Firefox y
// WebKit describen de forma distinta el mismo fallo de red.
export const NETWORK_ERROR_MESSAGE = 'No se pudo conectar con el servidor. Revisa tu conexión e inténtalo nuevamente.'
export const UNAVAILABLE_MESSAGE = 'El servicio no está disponible en este momento. Inténtalo nuevamente en unos segundos.'

export async function api<T>(path: string, token: string, init: RequestInit = {}): Promise<T> {
  let response: Response
  try {
    response = await fetch(`/api/v1${path}`, {
      ...init,
      // Green IT: permite revalidar con ETag (304 sin cuerpo) en lugar de descargar siempre.
      cache: !init.method || init.method === 'GET' ? 'no-cache' : 'no-store',
      headers: {
        'Content-Type': 'application/json',
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
        ...init.headers,
      },
    })
  } catch (error) {
    // Una cancelación intencional (AbortController) no es un fallo de red.
    if ((error as Error).name === 'AbortError') throw error
    throw new Error(NETWORK_ERROR_MESSAGE)
  }
  const body = await response.json().catch(() => null)
  if (!response.ok) {
    const detail = body?.detail
    const message = typeof detail === 'string'
      ? detail
      : Array.isArray(detail)
        ? detail.map((item: { loc?: string[]; msg?: string }) => `${item.loc?.at(-1) || 'Dato'}: ${item.msg || 'inválido'}`).join('; ')
        : [502, 503, 504].includes(response.status)
          ? `${UNAVAILABLE_MESSAGE} (Error ${response.status})`
          : `Error ${response.status}`
    throw new Error(message)
  }
  return body as T
}
