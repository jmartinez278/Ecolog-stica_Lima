from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Client, Driver, Order, Vehicle


def order_counts_by_status(db: Session) -> dict[str, int]:
    rows = db.execute(select(Order.estado, func.count(Order.pedido_id)).group_by(Order.estado)).all()
    return {state: int(count) for state, count in rows}


def order_delivery_texts(db: Session) -> list[tuple[str, str | None]]:
    rows = db.execute(
        select(Order.direccion_entrega, Order.referencia_entrega).where(Order.estado != "CANCELADO")
    ).all()
    return [(address, reference) for address, reference in rows]


def fleet_aggregates(db: Session) -> list[tuple[str, int, Decimal]]:
    rows = db.execute(
        select(
            Vehicle.estado,
            func.count(Vehicle.vehiculo_id),
            func.coalesce(func.sum(Vehicle.capacidad_kg), 0),
        ).group_by(Vehicle.estado)
    ).all()
    return [(state, int(count), Decimal(capacity)) for state, count, capacity in rows]


def vehicle_emission_factors(db: Session) -> list[tuple[str, Decimal | None]]:
    rows = db.execute(select(Vehicle.estado, Vehicle.factor_emision_kg_co2_km)).all()
    return [(state, Decimal(factor) if factor is not None else None) for state, factor in rows]


def driver_counts_by_status(db: Session) -> dict[str, int]:
    rows = db.execute(select(Driver.estado, func.count(Driver.conductor_id)).group_by(Driver.estado)).all()
    return {state: int(count) for state, count in rows}


def client_counts_by_status(db: Session) -> dict[str, int]:
    rows = db.execute(select(Client.estado, func.count(Client.cliente_id)).group_by(Client.estado)).all()
    return {state: int(count) for state, count in rows}


def client_preference_texts(db: Session) -> list[tuple[str | None, str | None]]:
    rows = db.execute(select(Client.preferencia_entrega, Client.restriccion_acceso)).all()
    return [(pref, restr) for pref, restr in rows]
