from collections import Counter
from decimal import Decimal
import re
import unicodedata

from sqlalchemy.orm import Session

from app.repositories import dashboard as repo
from app.schemas.dashboard import (
    ClientSummary,
    DashboardSummaryOut,
    DistrictCount,
    DriverSummary,
    EmissionsSummary,
    FleetProfileItem,
    FleetSummary,
)

ORDER_STATES = ("PENDIENTE", "PLANIFICADO", "EN_RUTA", "ENTREGADO", "CANCELADO", "NO_ASIGNADO")
VEHICLE_STATES = ("DISPONIBLE", "EN_RUTA", "MANTENIMIENTO", "INACTIVO")
DRIVER_STATES = ("DISPONIBLE", "ASIGNADO", "DESCANSO", "INACTIVO")

# Factores de referencia (kg CO2e/km) — DEFRA/IPCC 2024 y Guía MINAM Perú:
# Diésel ligero: 0.25 | Gasolina: 0.21 | GNV: 0.16 | Eléctrico/Híbrido: 0.05
DEFAULT_EMISSION_FACTOR_KG_PER_KM = Decimal("0.25")
ESTIMATED_DISTANCE_KM_PER_ORDER = Decimal("8.5")
OPTIMIZATION_SAVINGS_RATIO = Decimal("0.18")
EMISSIONS_METHODOLOGY = (
    "Estimación operativa basada en pedidos no cancelados × 8,5 km promedio urbano en Lima Este "
    "× factor promedio de emisión de flota activa (respaldo 0,25 kg CO₂e/km diésel ligero; "
    "referencias: gasolina 0,21, GNV 0,16, eléctrico/híbrido 0,05 kg CO₂e/km). "
    "Ahorro potencial del 18 % por optimización de rutas declarado como estimación metodológica."
)
EMISSIONS_SOURCE = "DEFRA/IPCC 2024 y Guía de Huella de Carbono Perú (MINAM)"

LIMA_DISTRICTS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("San Juan de Lurigancho", ("san juan de lurigancho", "sjl")),
    ("El Agustino", ("el agustino",)),
    ("Santa Anita", ("santa anita",)),
    ("Ate", ("ate vitarte", "ate")),
    ("La Molina", ("la molina",)),
    ("San Luis", ("san luis",)),
    ("Santiago de Surco", ("santiago de surco", "surco")),
    ("Miraflores", ("miraflores",)),
    ("San Isidro", ("san isidro",)),
    ("San Borja", ("san borja",)),
    ("Chorrillos", ("chorrillos",)),
    ("Jesús María", ("jesus maria",)),
    ("Lince", ("lince",)),
    ("Pueblo Libre", ("pueblo libre",)),
    ("Magdalena del Mar", ("magdalena del mar", "magdalena")),
    ("San Miguel", ("san miguel",)),
    ("La Victoria", ("la victoria",)),
    ("Breña", ("brena",)),
    ("Rímac", ("rimac",)),
    ("Los Olivos", ("los olivos",)),
    ("Independencia", ("independencia",)),
    ("Comas", ("comas",)),
    ("San Martín de Porres", ("san martin de porres", "smp")),
    ("Villa El Salvador", ("villa el salvador", "ves")),
    ("Villa María del Triunfo", ("villa maria del triunfo", "vmt")),
    ("San Juan de Miraflores", ("san juan de miraflores", "sjm")),
    ("Lurigancho-Chosica", ("chosica", "lurigancho")),
    ("Callao", ("callao",)),
    ("Cercado de Lima", ("cercado de lima",)),
)


def _normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def _extract_district(*texts: str | None) -> str | None:
    combined = _normalize(" ".join(part for part in texts if part))
    if not combined:
        return None
    for canonical, aliases in LIMA_DISTRICTS:
        for alias in aliases:
            if re.search(rf"(?<![a-z0-9]){re.escape(alias)}(?![a-z0-9])", combined):
                return canonical
    return None


def _classify_emission_profile(factors: list[tuple[str, Decimal | None]]) -> list[FleetProfileItem]:
    buckets = {
        "Eléctrico / Híbrido (≤ 0,10 kg/km)": 0,
        "GNV / Bajo (0,11–0,18 kg/km)": 0,
        "Gasolina / Diésel ligero (0,19–0,28 kg/km)": 0,
        "Alto (> 0,28 kg/km)": 0,
        "Sin factor registrado": 0,
    }
    for _state, factor in factors:
        if factor is None:
            buckets["Sin factor registrado"] += 1
        elif factor <= Decimal("0.10"):
            buckets["Eléctrico / Híbrido (≤ 0,10 kg/km)"] += 1
        elif factor <= Decimal("0.18"):
            buckets["GNV / Bajo (0,11–0,18 kg/km)"] += 1
        elif factor <= Decimal("0.28"):
            buckets["Gasolina / Diésel ligero (0,19–0,28 kg/km)"] += 1
        else:
            buckets["Alto (> 0,28 kg/km)"] += 1
    return [FleetProfileItem(label=label, count=count) for label, count in buckets.items() if count > 0]


def get_summary(db: Session) -> DashboardSummaryOut:
    raw_orders = repo.order_counts_by_status(db)
    orders_by_status = {state: raw_orders.get(state, 0) for state in ORDER_STATES}
    total_orders = sum(orders_by_status.values())
    active_orders = total_orders - orders_by_status["CANCELADO"]

    fleet_rows = repo.fleet_aggregates(db)
    fleet_by_state = {state: 0 for state in VEHICLE_STATES}
    total_vehicles = 0
    available_vehicles = 0
    total_capacity_kg = Decimal("0")
    available_capacity_kg = Decimal("0")
    for state, count, capacity in fleet_rows:
        if state in fleet_by_state:
            fleet_by_state[state] = count
        total_vehicles += count
        total_capacity_kg += capacity
        if state == "DISPONIBLE":
            available_vehicles = count
            available_capacity_kg = capacity

    vehicle_factors = repo.vehicle_emission_factors(db)
    by_emission_profile = _classify_emission_profile(vehicle_factors)

    raw_drivers = repo.driver_counts_by_status(db)
    drivers_by_state = {state: raw_drivers.get(state, 0) for state in DRIVER_STATES}
    total_drivers = sum(drivers_by_state.values())
    available_drivers = drivers_by_state["DISPONIBLE"]
    active_drivers = drivers_by_state["DISPONIBLE"] + drivers_by_state["ASIGNADO"]

    raw_clients = repo.client_counts_by_status(db)
    total_clients = sum(raw_clients.values())
    active_clients = raw_clients.get("ACTIVO", 0)

    district_counter: Counter[str] = Counter()
    order_texts = repo.order_delivery_texts(db)
    if order_texts:
        for address, reference in order_texts:
            district = _extract_district(address, reference) or "Otros / Sin distrito"
            district_counter[district] += 1
    else:
        for pref, restr in repo.client_preference_texts(db):
            district = _extract_district(pref, restr)
            if district:
                district_counter[district] += 1

    by_district = [
        DistrictCount(district=district, count=count)
        for district, count in sorted(district_counter.items(), key=lambda item: (-item[1], item[0]))[:8]
    ]

    active_factors = [factor for state, factor in vehicle_factors if state != "INACTIVO" and factor is not None]
    if active_factors:
        avg_factor = sum(active_factors, Decimal("0")) / Decimal(len(active_factors))
    else:
        avg_factor = DEFAULT_EMISSION_FACTOR_KG_PER_KM

    estimated_total = Decimal(active_orders) * ESTIMATED_DISTANCE_KM_PER_ORDER * avg_factor
    avg_per_order = (ESTIMATED_DISTANCE_KM_PER_ORDER * avg_factor) if active_orders > 0 else Decimal("0")
    potential_savings = estimated_total * OPTIMIZATION_SAVINGS_RATIO

    return DashboardSummaryOut(
        total_orders=total_orders,
        orders_by_status=orders_by_status,
        fleet=FleetSummary(
            total_vehicles=total_vehicles,
            available_vehicles=available_vehicles,
            total_capacity_kg=round(float(total_capacity_kg), 2),
            available_capacity_kg=round(float(available_capacity_kg), 2),
            by_state=fleet_by_state,
            by_emission_profile=by_emission_profile,
        ),
        drivers=DriverSummary(
            total_drivers=total_drivers,
            active_drivers=active_drivers,
            available_drivers=available_drivers,
            by_state=drivers_by_state,
        ),
        clients=ClientSummary(
            total_clients=total_clients,
            active_clients=active_clients,
            by_district=by_district,
        ),
        emissions=EmissionsSummary(
            estimated_total_kg_co2e=round(float(estimated_total), 2),
            avg_kg_co2e_per_order=round(float(avg_per_order), 2),
            potential_savings_kg_co2e=round(float(potential_savings), 2),
            optimization_savings_pct=round(float(OPTIMIZATION_SAVINGS_RATIO * 100), 1),
            avg_emission_factor_kg_per_km=round(float(avg_factor), 4),
            estimated_distance_km_per_order=float(ESTIMATED_DISTANCE_KM_PER_ORDER),
            active_orders_count=active_orders,
            methodology=EMISSIONS_METHODOLOGY,
            source=EMISSIONS_SOURCE,
        ),
    )
