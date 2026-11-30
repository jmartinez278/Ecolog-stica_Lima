from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from app.models import Client, Driver, Order, Vehicle


def test_dashboard_requires_authentication(context):
    response = context["client"].get("/api/v1/dashboard/summary")
    assert response.status_code == 401
    assert response.headers["cache-control"] == "no-store"


def test_dashboard_empty_database(context):
    response = context["client"].get("/api/v1/dashboard/summary", headers=context["auditor"])
    assert response.status_code == 200
    assert response.headers["cache-control"] == "private, no-cache"
    assert "etag" in response.headers
    data = response.json()

    assert data["total_orders"] == 0
    assert data["orders_by_status"] == {
        "PENDIENTE": 0,
        "PLANIFICADO": 0,
        "EN_RUTA": 0,
        "ENTREGADO": 0,
        "CANCELADO": 0,
        "NO_ASIGNADO": 0,
    }
    assert data["fleet"]["total_vehicles"] == 0
    assert data["fleet"]["available_vehicles"] == 0
    assert data["fleet"]["total_capacity_kg"] == 0.0
    assert data["fleet"]["available_capacity_kg"] == 0.0
    assert data["fleet"]["by_emission_profile"] == []
    assert data["drivers"]["total_drivers"] == 0
    assert data["drivers"]["active_drivers"] == 0
    assert data["clients"]["total_clients"] == 1
    assert data["clients"]["active_clients"] == 1
    assert data["clients"]["by_district"] == []

    emissions = data["emissions"]
    assert emissions["estimated_total_kg_co2e"] == 0.0
    assert emissions["avg_kg_co2e_per_order"] == 0.0
    assert emissions["potential_savings_kg_co2e"] == 0.0
    assert emissions["avg_emission_factor_kg_per_km"] == 0.25
    assert emissions["estimated_distance_km_per_order"] == 8.5
    assert emissions["active_orders_count"] == 0
    assert "DEFRA/IPCC 2024" in emissions["source"]
    assert "MINAM" in emissions["source"]


def test_dashboard_with_operational_data_and_emissions_and_etag(context):
    factory = context["factory"]
    with factory() as db:
        client_extra = Client(
            cliente_id=uuid4(),
            nombre="Mercado Santa Anita",
            email="mercado@santaanita.test",
            estado="ACTIVO",
        )
        client_inactive = Client(
            cliente_id=uuid4(),
            nombre="Cliente Inactivo",
            email="inactivo@example.test",
            estado="INACTIVO",
        )
        db.add_all([client_extra, client_inactive])
        db.flush()

        # Flota: 2 activos con factor (0.20 y 0.10 -> promedio 0.15), 1 mantenimiento sin factor, 1 inactivo (0.50 ignorado)
        db.add_all([
            Vehicle(
                placa="ECO-001", marca="Toyota", modelo="Hiace",
                capacidad_kg=Decimal("1200.00"), capacidad_m3=Decimal("8.00"),
                factor_emision_kg_co2_km=Decimal("0.200000"), estado="DISPONIBLE",
            ),
            Vehicle(
                placa="ECO-002", marca="BYD", modelo="T3 EV",
                capacidad_kg=Decimal("800.00"), capacidad_m3=Decimal("5.00"),
                factor_emision_kg_co2_km=Decimal("0.100000"), estado="DISPONIBLE",
            ),
            Vehicle(
                placa="ECO-003", marca="Isuzu", modelo="NLR",
                capacidad_kg=Decimal("2500.00"), capacidad_m3=Decimal("14.00"),
                factor_emision_kg_co2_km=None, estado="MANTENIMIENTO",
            ),
            Vehicle(
                placa="ECO-004", marca="Hyundai", modelo="HD",
                capacidad_kg=Decimal("3000.00"), capacidad_m3=Decimal("18.00"),
                factor_emision_kg_co2_km=Decimal("0.500000"), estado="INACTIVO",
            ),
        ])

        db.add_all([
            Driver(nombres="Ana", apellidos="Pérez", numero_licencia="L-01", categoria_licencia="A-IIb", estado="DISPONIBLE"),
            Driver(nombres="Luis", apellidos="Gómez", numero_licencia="L-02", categoria_licencia="A-IIb", estado="ASIGNADO"),
            Driver(nombres="Rosa", apellidos="Díaz", numero_licencia="L-03", categoria_licencia="A-IIa", estado="DESCANSO"),
            Driver(nombres="Juan", apellidos="Ruiz", numero_licencia="L-04", categoria_licencia="A-I", estado="INACTIVO"),
        ])

        start = datetime(2026, 11, 10, 14, 0, tzinfo=timezone.utc)
        end = datetime(2026, 11, 10, 17, 0, tzinfo=timezone.utc)
        db.add_all([
            Order(
                cliente_id=client_extra.cliente_id, codigo_pedido="PED-D1",
                direccion_entrega="Av. Próceres 120, San Juan de Lurigancho",
                latitud=Decimal("-12.00"), longitud=Decimal("-77.00"),
                peso_kg=Decimal("30.00"), volumen_m3=Decimal("0.200"),
                ventana_inicio=start, ventana_fin=end, estado="PENDIENTE",
            ),
            Order(
                cliente_id=client_extra.cliente_id, codigo_pedido="PED-D2",
                direccion_entrega="Jr. Las Flores 45, SJL",
                latitud=Decimal("-12.01"), longitud=Decimal("-77.01"),
                peso_kg=Decimal("20.00"), volumen_m3=Decimal("0.150"),
                ventana_inicio=start, ventana_fin=end, estado="EN_RUTA",
            ),
            Order(
                cliente_id=client_extra.cliente_id, codigo_pedido="PED-D3",
                direccion_entrega="Av. La Cultura 300, Santa Anita",
                latitud=Decimal("-12.04"), longitud=Decimal("-76.97"),
                peso_kg=Decimal("45.00"), volumen_m3=Decimal("0.300"),
                ventana_inicio=start, ventana_fin=end, estado="ENTREGADO",
            ),
            Order(
                cliente_id=client_extra.cliente_id, codigo_pedido="PED-D4",
                direccion_entrega="Av. Nicolás Ayllón 500, Ate",
                latitud=Decimal("-12.03"), longitud=Decimal("-76.93"),
                peso_kg=Decimal("10.00"), volumen_m3=Decimal("0.100"),
                ventana_inicio=start, ventana_fin=end, estado="CANCELADO",
            ),
        ])
        db.commit()

    response = context["client"].get("/api/v1/dashboard/summary", headers=context["operator"])
    assert response.status_code == 200
    etag = response.headers["etag"]
    data = response.json()

    assert data["total_orders"] == 4
    assert data["orders_by_status"]["PENDIENTE"] == 1
    assert data["orders_by_status"]["EN_RUTA"] == 1
    assert data["orders_by_status"]["ENTREGADO"] == 1
    assert data["orders_by_status"]["CANCELADO"] == 1
    assert data["orders_by_status"]["PLANIFICADO"] == 0

    assert data["fleet"]["total_vehicles"] == 4
    assert data["fleet"]["available_vehicles"] == 2
    assert data["fleet"]["total_capacity_kg"] == 7500.0
    assert data["fleet"]["available_capacity_kg"] == 2000.0
    assert data["fleet"]["by_state"]["MANTENIMIENTO"] == 1
    assert len(data["fleet"]["by_emission_profile"]) == 4

    assert data["drivers"]["total_drivers"] == 4
    assert data["drivers"]["active_drivers"] == 2
    assert data["drivers"]["available_drivers"] == 1

    assert data["clients"]["total_clients"] == 3
    assert data["clients"]["active_clients"] == 2
    assert data["clients"]["by_district"] == [
        {"district": "San Juan de Lurigancho", "count": 2},
        {"district": "Santa Anita", "count": 1},
    ]

    # 3 pedidos no cancelados * 8.5 km * 0.15 kg/km = 3.825 -> 3.83 kg CO2e
    emissions = data["emissions"]
    assert emissions["active_orders_count"] == 3
    assert emissions["avg_emission_factor_kg_per_km"] == 0.15
    assert emissions["estimated_total_kg_co2e"] == 3.83
    assert emissions["avg_kg_co2e_per_order"] == 1.27
    assert emissions["potential_savings_kg_co2e"] == 0.69
    assert emissions["optimization_savings_pct"] == 18.0

    # Validación condicional ETag -> 304 Not Modified sin cuerpo
    cached = context["client"].get(
        "/api/v1/dashboard/summary",
        headers={**context["operator"], "If-None-Match": etag},
    )
    assert cached.status_code == 304
    assert cached.content == b""


def test_dashboard_client_preference_district_fallback(context):
    with context["factory"]() as db:
        db.add(
            Client(
                cliente_id=uuid4(),
                nombre="Distribuidora Este",
                preferencia_entrega="Entregas en El Agustino antes de las 11:00",
                estado="ACTIVO",
            )
        )
        db.commit()

    response = context["client"].get("/api/v1/dashboard/summary", headers=context["operator"])
    assert response.status_code == 200
    assert response.json()["clients"]["by_district"] == [{"district": "El Agustino", "count": 1}]
