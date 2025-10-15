import os
import pandas as pd
import psycopg2
import requests
from datetime import datetime
import matplotlib.pyplot as plt

def fetch_and_store_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum,solana"
    }

    response = requests.get(url, params=params)
    data = response.json()

    df = pd.DataFrame(data)[["id", "symbol", "current_price", "market_cap", "last_updated"]]

    # Guardar CSV
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = f"/data/assets_{timestamp}.csv"
    df.to_csv(output_path, index=False)
    print(f"✅ CSV guardado en {output_path}")

    # Insertar en PostgreSQL
    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "postgres"),
        database=os.getenv("POSTGRES_DB", "financial_data"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "postgres"),
    )
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS assets_prices (
        id TEXT,
        symbol TEXT,
        current_price NUMERIC,
        market_cap NUMERIC,
        last_updated TIMESTAMP
    )
    """)

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO assets_prices (id, symbol, current_price, market_cap, last_updated)
            VALUES (%s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Datos insertados en PostgreSQL")

        # --- Generar gráfico de barras ---
    plt.figure(figsize=(8,5))
    plt.bar(df['id'], df['current_price'], color='skyblue')
    plt.title('Precio de los activos')
    plt.xlabel('Activo')
    plt.ylabel('Precio')
    plt.tight_layout()
    chart_path = f"/data/assets_chart.png"
    plt.savefig(chart_path)
    plt.close()
    print(f"Gráfico guardado en: {chart_path}")

if __name__ == "__main__":
    fetch_and_store_data()
