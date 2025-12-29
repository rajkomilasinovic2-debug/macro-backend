from fastapi import FastAPI
import requests
import os
from supabase import create_client

app = FastAPI()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

def get_price(symbol):
    url = f"https://query1.finance.yahoo.com/v7/finance/quote?symbols={symbol}"
    r = requests.get(url).json()
    return r["quoteResponse"]["result"][0]["regularMarketPrice"]

@app.get("/update")
def update():
    assets = supabase.table("assets").select("*").execute().data

    for a in assets:
        try:
            price = get_price(a["symbol"])
            supabase.table("market_data").insert({
                "asset_id": a["id"],
                "price": price,
                "change_24h": 0
            }).execute()
        except:
            pass

    return {"status": "ok"}
