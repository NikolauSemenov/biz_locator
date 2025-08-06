
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncConnection
from starlette.status import HTTP_404_NOT_FOUND

from src.domain.schemas.organization import OrganizationOut
from src.repositories import organization_repo


async def fetch_organizations_by_building_id(conn: AsyncConnection, building_id: int) -> list[OrganizationOut]:
    rows = await organization_repo.get_organizations_by_building_id(conn, building_id)
    if not rows:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No organizations found for this building")
    return [OrganizationOut(**row) for row in rows]


async def fetch_organizations_by_activity(conn: AsyncConnection, activity_id: int) -> list[OrganizationOut]:
    rows = await organization_repo.get_organizations_by_activity(conn, activity_id)
    if not rows:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No organizations found for this activity")
    return [OrganizationOut(**row) for row in rows]


async def fetch_organizations_by_area(
    conn: AsyncConnection,
    lat: float,
    lon: float,
    radius: float | None = None,
    min_lat: float | None = None,
    max_lat: float | None = None,
    min_lon: float | None = None,
    max_lon: float | None = None,
) -> list[OrganizationOut]:
    rows = await organization_repo.get_organizations_by_area(
        conn, lat, lon, radius, min_lat, max_lat, min_lon, max_lon
    )
    if not rows:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No organizations found in area")
    return [OrganizationOut(**row) for row in rows]


async def fetch_organization_by_id(conn: AsyncConnection, org_id: int) -> OrganizationOut:
    row = await organization_repo.get_organization_by_id(conn, org_id)
    if not row:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Organization not found")
    return OrganizationOut(**row)


async def fetch_organizations_by_activity_tree(conn: AsyncConnection, root_activity_id: int) -> list[OrganizationOut]:
    rows = await organization_repo.get_organization_ids_by_activity_tree(conn, root_activity_id)
    if not rows:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No organizations found in activity subtree")
    return [OrganizationOut(**row) for row in rows]


async def fetch_organizations_by_name_fragment(conn: AsyncConnection, name_fragment: str) -> list[OrganizationOut]:
    rows = await organization_repo.get_organizations_by_name_fragment(conn, name_fragment)
    if not rows:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No organizations found by name")
    return [OrganizationOut(**row) for row in rows]
