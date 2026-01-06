import pandas as pd

print("Iniciando processamento da camada TRUSTED")

# Caminhos
INPUT_PATH = "data/raw/application_events.csv"
OUTPUT_PATH = "data/trusted/application_events_trusted.csv"

# Leitura
df = pd.read_csv(INPUT_PATH)
print(f"Registros lidos: {len(df)}")

# Validação de schema
expected_columns = [
    "event_id",
    "system_name",
    "event_type",
    "response_time",
    "event_date"
]

if not set(expected_columns).issubset(df.columns):
    raise ValueError("Colunas esperadas não encontradas no dataset")

# Tratamento
df.dropna(inplace=True)
df = df[df["response_time"] > 0]

df["event_date"] = pd.to_datetime(df["event_date"])
df["system_name"] = df["system_name"].str.upper()
df["event_type"] = df["event_type"].str.upper()

# Estatísticas básicas
media_tempo_resposta = df["response_time"].mean()
p95_tempo_resposta = df["response_time"].quantile(0.95)

print(f"Tempo médio de resposta: {media_tempo_resposta:.2f} ms")
print(f"P95 tempo de resposta: {p95_tempo_resposta:.2f} ms")

# Salvar TRUSTED
df.to_csv(OUTPUT_PATH, index=False)
print("Arquivo TRUSTED gerado com sucesso!")
print(f"Local: {OUTPUT_PATH}")