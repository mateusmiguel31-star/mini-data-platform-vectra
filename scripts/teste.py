import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

print("Mini Data Platform - Vectra")
print("Nome fake:", fake.name())
print("Número aleatório:", np.random.randint(1, 100))

df = pd.DataFrame({
    "valor": np.random.randint(1, 100, 5)
})

print("DataFrame de teste:")
print(df)