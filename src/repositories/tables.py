from sqlalchemy import Table, Column, Integer, String, Float, MetaData, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import ARRAY

metadata = MetaData()


building = Table(
    "buildings",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("address", String, nullable=False, unique=True),
    Column("latitude", Float, nullable=False),
    Column("longitude", Float, nullable=False),
    UniqueConstraint('address', 'latitude', "longitude",  name='idx_address_latitude_longitude')
)


activity = Table(
    "activities",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False, unique=True),
    Column("parent_id", Integer, ForeignKey("activities.id", ondelete="SET NULL"), nullable=True),
)


organization = Table(
    "organizations",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False, unique=True),
    Column("phones", ARRAY(String), nullable=False),
    Column("building_id", Integer, ForeignKey("buildings.id")),
    Column("activity_id", Integer, ForeignKey("activities.id")),
)
