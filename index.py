from fastapi import FastAPI, Query
import aiohttp
import asyncio

app = FastAPI()

PAYTM_STATUS_URL = "https://securegw.paytm.in/merchant-status/getTxnStatus"

@app.get("/")
async def check_txn(mid: str = Query(...), oid: str = Query(...)):
    payload = {
        "MID": mid,
        "ORDERID": oid
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(PAYTM_STATUS_URL, json=payload, headers=headers) as resp:
                # If Paytm returns a 200, we parse the JSON
                if resp.status == 200:
                    data = await resp.json()
                    return data
                else:
                    return {
                        "STATUS": "ERROR",
                        "RESPMSG": f"Paytm Server returned status {resp.status}"
                    }
    except Exception as e:
        return {
            "STATUS": "ERROR",
            "RESPMSG": str(e)
        }
      
