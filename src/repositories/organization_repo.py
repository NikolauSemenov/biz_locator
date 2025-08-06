from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncConnection

from src.repositories import tables


async def get_organizations_by_building_id(conn: AsyncConnection, building_id: int):
    result = await conn.execute(
        select(
            tables.organization.c.id,
            tables.organization.c.name,
            tables.organization.c.building_id,
            tables.organization.c.activity_id,
        )
        .where(tables.organization.c.building_id == building_id)
    )
    return result.mappings().all()


async def get_organizations_by_activity(conn: AsyncConnection, activity_id: int):
    result = await conn.execute(
        select(tables.organization)
        .where(
            tables.organization.c.activity_id == activity_id
        )
    )
    return result.mappings().all()


async def get_organizations_by_area(
    conn: AsyncConnection,
    lat: float,
    lon: float,
    radius: float = None,
    min_lat: float = None,
    max_lat: float = None,
    min_lon: float = None,
    max_lon: float = None,
):
    EARTH_RADIUS_KM = 6371

    org = tables.organization
    bld = tables.building

    join_stmt = org.join(bld, org.c.building_id == bld.c.id)

    stmt = (
        select(
            org.c.id.label("organization_id"),
            org.c.name.label("organization_name"),
            org.c.activity_id,
            bld.c.id.label("building_id"),
            bld.c.latitude,
            bld.c.longitude,
            bld.c.address
        )
        .select_from(join_stmt)
    )

    if radius is not None:
        lat_rad = func.radians(lat)
        lon_rad = func.radians(lon)
        bld_lat_rad = func.radians(bld.c.latitude)
        bld_lon_rad = func.radians(bld.c.longitude)

        distance_expr = EARTH_RADIUS_KM * func.acos(
            func.sin(lat_rad) * func.sin(bld_lat_rad) +
            func.cos(lat_rad) * func.cos(bld_lat_rad) * func.cos(bld_lon_rad - lon_rad)
        )

        stmt = stmt.where(distance_expr <= radius)

    elif all(v is not None for v in [min_lat, max_lat, min_lon, max_lon]):
        stmt = stmt.where(
            and_(
                bld.c.latitude >= min_lat,
                bld.c.latitude <= max_lat,
                bld.c.longitude >= min_lon,
                bld.c.longitude <= max_lon,
            )
        )
    else:
        return []

    result = await conn.execute(stmt)
    return result.mappings().all()


async def get_organization_by_id(conn, org_id: int):
    stmt = select(tables.organization).where(tables.organization.c.id == org_id)
    result = await conn.execute(stmt)
    return result.mappings().first()


async def get_organization_ids_by_activity_tree(conn: AsyncConnection, root_activity_id: int):
    activity = tables.activity
    organization = tables.organization

    descendants = select(activity.c.id).where(activity.c.id == root_activity_id).cte(name="descendants", recursive=True)
    activity_alias = activity.alias()
    descendants = descendants.union_all(
        select(activity_alias.c.id).where(activity_alias.c.parent_id == descendants.c.id)
    )

    stmt = (
        select(organization)
        .where(organization.c.activity_id.in_(select(descendants.c.id)))
    )

    result = await conn.execute(stmt)
    return result.mappings().all()


async def get_organizations_by_name_fragment(conn: AsyncConnection, name_fragment: str):
    query = select(tables.organization).where(
        tables.organization.c.name.ilike(f"%{name_fragment}%")
    )
    result = await conn.execute(query)
    return result.mappings().all()
