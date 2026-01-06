import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

dados = []

for i in range(2000):
    dados.append({
        "event_id": i + 1,
        "system_name": np.random.choice(
            ["ERP", "CRM", "ECOMMERCE", "API_GATEWAY"]
        ),
        "event_type": np.random.choice(
            ["INFO", "WARNING", "ERROR"]
        ),
        "response_time": np.random.randint(50, 2000),
        "event_date": fake.date_time_between(
            start_date="-30d",
            end_date="now"
        )
    })

df = pd.DataFrame(dados)

df.to_csv(
    "data/raw/application_events.csv",
    index=False
)

print("Arquivo application_events.csv criado com sucesso!")
print(df.head())