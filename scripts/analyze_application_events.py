import pandas as pd

print("Iniciando análise de dados operacionais")

INPUT_PATH = "data/trusted/application_events_trusted.csv"
OUTPUT_PATH = "data/trusted/aggregated_metrics.csv"

df = pd.read_csv(INPUT_PATH)

# Métricas por sistema
events_per_system = (
    df.groupby("system_name")
    .agg(
        total_events=("event_id", "count"),
        avg_response_time=("response_time", "mean"),
        p95_response_time=("response_time", lambda x: x.quantile(0.95))
    )
    .reset_index()
)

print("\nMétricas por sistema:")
print(events_per_system)

# Salvar agregados
events_per_system.to_csv(OUTPUT_PATH, index=False)

print("\nArquivo de métricas agregadas salvo com sucesso!")
print(f"Local: {OUTPUT_PATH}")