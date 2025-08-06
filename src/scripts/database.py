import asyncio

import sqlalchemy
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import create_async_engine

from src.repositories.tables import building, activity, organization
from src.core.settings import settings


DATABASE_URL = (
    f"postgresql+asyncpg://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@"
    f"{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
)

engine = create_async_engine(DATABASE_URL, echo=False)


async def populate_data():
    async with engine.begin() as conn:

        building_data = [
            {"address": "г. Москва, ул. Ленина 1, офис 3", "latitude": 55.7558, "longitude": 37.6176},
            {"address": "г. Новосибирск, ул. Блюхера 32/1", "latitude": 55.0415, "longitude": 82.9346},
        ]

        building_ids = []
        for data in building_data:
            query_building = insert(building).values(data)
            result = await conn.execute(
                query_building.on_conflict_do_nothing(
                    index_elements=["address"]
                ).returning(building.c.id)
            )
            try:
                data = result.scalar_one()
            except sqlalchemy.exc.NoResultFound:
                print("✅ Тестовые данные уже были добавлены.")
                return
            building_ids.append(data)
        result = await conn.execute(
            insert(activity).values(name="Еда").returning(activity.c.id)
        )
        food_id = result.scalar_one()

        result = await conn.execute(
            insert(activity).values(name="Автомобили").returning(activity.c.id)
        )
        auto_id = result.scalar_one()

        result = await conn.execute(
            insert(activity).values(name="Мясная продукция", parent_id=food_id).returning(activity.c.id)
        )
        meat_id = result.scalar_one()

        result = await conn.execute(
            insert(activity).values(name="Молочная продукция", parent_id=food_id).returning(activity.c.id)
        )
        milk_id = result.scalar_one()

        result = await conn.execute(
            insert(activity).values(name="Грузовые", parent_id=auto_id).returning(activity.c.id)
        )
        truck_id = result.scalar_one()

        result = await conn.execute(
            insert(activity).values(name="Легковые", parent_id=auto_id).returning(activity.c.id)
        )
        car_id = result.scalar_one()

        await conn.execute(
            insert(activity).values(name="Запчасти", parent_id=car_id).returning(activity.c.id)
        )

        await conn.execute(
            insert(activity).values(name="Аксессуары", parent_id=car_id).returning(activity.c.id)
        )

        organizations = [
            {
                "name": "ООО Рога и Копыта",
                "phones": ["2-222-222", "3-333-333", "8-923-666-13-13"],
                "building_id": building_ids[0],
                "activity_id": meat_id,
            },
            {
                "name": "Молоко Сибири",
                "phones": ["8-800-123-45-67"],
                "building_id": building_ids[1],
                "activity_id": milk_id,
            },
            {
                "name": "ГрузАвтоСнаб",
                "phones": ["7-777-777"],
                "building_id": building_ids[1],
                "activity_id": truck_id,
            },
        ]

        await conn.execute(insert(organization), organizations)

    print("✅ Тестовые данные успешно добавлены.")


if __name__ == "__main__":
    asyncio.run(populate_data())
