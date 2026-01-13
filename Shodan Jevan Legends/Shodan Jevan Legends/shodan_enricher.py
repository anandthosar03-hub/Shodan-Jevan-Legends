import asyncio
import os
try:
    from shodan import Shodan, APIError
    HAVE_SHODAN = True
except Exception:
    HAVE_SHODAN = False
import requests

async def shodan_enrich(api_key: str, ip: str):
    if not api_key:
        return {"error": "no_api_key"}
    loop = asyncio.get_running_loop()
    if HAVE_SHODAN:
        def _call():
            client = Shodan(api_key)
            try:
                return client.host(ip)
            except APIError as e:
                return {"error": str(e)}
        return await loop.run_in_executor(None, _call)
    else:
        def _call():
            url = f"https://api.shodan.io/shodan/host/{ip}?key={api_key}"
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                return r.json()
            else:
                return {"error": f"http_{r.status_code}"}
        return await loop.run_in_executor(None, _call)
