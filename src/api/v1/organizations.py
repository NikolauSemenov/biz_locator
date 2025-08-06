from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncConnection
from starlette.status import HTTP_404_NOT_FOUND

from src.api.dependencies import get_conn_db, check_api_key
from src.domain.schemas.organization import OrganizationOut
from src.services import organization_service as service

router = APIRouter(tags=["Organizations"], dependencies=[Depends(check_api_key)])


@router.get(
    "/by-building/{building_id}",
    response_model=list[OrganizationOut],
    responses={HTTP_404_NOT_FOUND: {"description": "No organizations found for this building"}},
)
async def organizations_in_building(
    building_id: int,
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organizations_by_building_id(conn, building_id)


@router.get(
    "/by-activity/{activity_id}",
    response_model=list[OrganizationOut],
    responses={HTTP_404_NOT_FOUND: {"description": "No organizations found for this activity"}},

)
async def organizations_by_activity(
    activity_id: int,
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organizations_by_activity(conn, activity_id)


@router.get(
    "/by-area",
    response_model=list[OrganizationOut],
    responses={HTTP_404_NOT_FOUND: {"description": "No organizations found in area"}},
)
async def organizations_by_area(
    lat: float = Query(...),
    lon: float = Query(...),
    radius: float | None = Query(None),
    min_lat: float | None = Query(None),
    max_lat: float | None = Query(None),
    min_lon: float | None = Query(None),
    max_lon: float | None = Query(None),
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organizations_by_area(
        conn=conn,
        lat=lat,
        lon=lon,
        radius=radius,
        min_lat=min_lat,
        max_lat=max_lat,
        min_lon=min_lon,
        max_lon=max_lon
    )


@router.get(
    "/get-organization/{organization_id}",
    response_model=OrganizationOut,
    responses={HTTP_404_NOT_FOUND: {"description": "Organization not found"}},
)
async def get_organization(
    organization_id: int,
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organization_by_id(conn, organization_id)


@router.get(
    "/search/by-activity-root",
    response_model=list[OrganizationOut],
    responses={HTTP_404_NOT_FOUND: {"description": "No organizations found in activity subtree"}},
)
async def search_organizations_by_activity_root(
    activity_id: int,
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organizations_by_activity_tree(conn, activity_id)


@router.get(
    "/search-by-name",
    response_model=list[OrganizationOut],
    responses={HTTP_404_NOT_FOUND: {"description": "No organizations found by name"}},
)
async def search_organizations_by_name(
    name: str = Query(..., min_length=2, description="Part of the organization's name"),
    conn: AsyncConnection = Depends(get_conn_db),
):
    return await service.fetch_organizations_by_name_fragment(conn, name)
