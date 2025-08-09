import os
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, select

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://energy_user:EnergyPass123%21@localhost:3306/EConsumoAR"
)

engine = create_engine(DATABASE_URL, echo=False, future=True)
metadata = MetaData()

appliances = Table(
    "appliances",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("avg_kwh", Integer)
)


def get_recommendations(total_kwh: int) -> list[str]:
    recomendaciones = []

    if not total_kwh:
        recomendaciones.append("No se pudo determinar el consumo. Revisá que la factura sea legible.")
        return recomendaciones

    if total_kwh > 700:
        recomendaciones.append(
            "Tu consumo es alto. Considerá revisar el uso de los artefactos que más energía consumen."
        )
    elif 400 < total_kwh <= 700:
        recomendaciones.append(
            "Tu consumo es moderado. Podés optimizar usando electrodomésticos de bajo consumo."
        )
    else:
        recomendaciones.append(
            "¡Felicitaciones! Tu consumo es eficiente. Mantené tus hábitos responsables."
        )

    with engine.connect() as conn:
        stmt = select(appliances.c.name, appliances.c.avg_kwh)
        for row in conn.execute(stmt):
            if row.avg_kwh and total_kwh > row.avg_kwh:
                recomendaciones.append(
                    f"Revisá el uso de {row.name} (promedio {row.avg_kwh} kWh) para reducir más tu consumo."
                )

    return recomendaciones
