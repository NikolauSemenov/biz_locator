from pydantic import BaseModel


class OrganizationOut(BaseModel):
    id: int
    name: str
    building_id: int
    activity_id: int
