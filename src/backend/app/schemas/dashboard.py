from pydantic import BaseModel


class FleetProfileItem(BaseModel):
    label: str
    count: int


class FleetSummary(BaseModel):
    total_vehicles: int
    available_vehicles: int
    total_capacity_kg: float
    available_capacity_kg: float
    by_state: dict[str, int]
    by_emission_profile: list[FleetProfileItem]


class DriverSummary(BaseModel):
    total_drivers: int
    active_drivers: int
    available_drivers: int
    by_state: dict[str, int]


class DistrictCount(BaseModel):
    district: str
    count: int


class ClientSummary(BaseModel):
    total_clients: int
    active_clients: int
    by_district: list[DistrictCount]


class EmissionsSummary(BaseModel):
    estimated_total_kg_co2e: float
    avg_kg_co2e_per_order: float
    potential_savings_kg_co2e: float
    optimization_savings_pct: float
    avg_emission_factor_kg_per_km: float
    estimated_distance_km_per_order: float
    active_orders_count: int
    methodology: str
    source: str


class DashboardSummaryOut(BaseModel):
    total_orders: int
    orders_by_status: dict[str, int]
    fleet: FleetSummary
    drivers: DriverSummary
    clients: ClientSummary
    emissions: EmissionsSummary
