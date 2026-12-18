"""Fetch current crypto prices from CoinGecko and append them to a Spark table."""

from datetime import datetime, timezone
from decimal import Decimal

import requests
from pyspark.sql import SparkSession
from pyspark.sql.types import (
    DecimalType,
    StringType,
    StructField,
    StructType,
    TimestampType,
)

TABLE = "cryptoprices.historicalprices.coinprices"
API_URL = "https://api.coingecko.com/api/v3/simple/price"

# CoinGecko coin ID -> ticker symbol stored in the table
COINS = {
    "bitcoin": "BTC",
    "ethereum": "ETH",
    "ripple": "XRP",
}

SCHEMA = StructType([
    StructField("coin", StringType(), False),
    StructField("price_usd", DecimalType(20, 8), False),
    StructField("datestamp", TimestampType(), False),
])


def fetch_prices():
    """Return {coin_id: {"usd": Decimal}} from CoinGecko."""
    resp = requests.get(
        API_URL,
        params={"ids": ",".join(COINS), "vs_currencies": "usd"},
        headers={"Accept": "application/json"},
        timeout=(3.05, 10),
    )
    resp.raise_for_status()
    # Parse numbers straight to Decimal so prices never pass through float
    return resp.json(parse_float=Decimal, parse_int=Decimal)


def build_records(data, timestamp):
    records = []
    for coin_id, symbol in COINS.items():
        price = data.get(coin_id, {}).get("usd")
        if price is None:
            print(f"Warning: no USD price returned for {coin_id}")
            continue
        records.append((symbol, price, timestamp))
    return records


def main():
    data = fetch_prices()
    records = build_records(data, datetime.now(timezone.utc))

    if not records:
        print("No price data returned.")
        return

    spark = SparkSession.builder.getOrCreate()
    df = spark.createDataFrame(records, schema=SCHEMA)
    df.write.mode("append").saveAsTable(TABLE)
    df.show(truncate=False)


if __name__ == "__main__":
    main()
