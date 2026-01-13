import asyncio
from .active_scanner import scan_ports
from .shodan_enricher import shodan_enrich
from typing import List

async def orchestrator(ip: str, ports: List[int], shodan_key: str = None, concurrency: int = 200):
    active = await scan_ports(ip, ports, concurrency=concurrency)
    shodan_data = None
    if shodan_key:
        shodan_data = await shodan_enrich(shodan_key, ip)
    # simple combine
    return {"ip": ip, "active": active, "shodan": shodan_data}

def run_sync(ip: str, ports: List[int], shodan_key: str = None, concurrency: int = 200):
    return asyncio.run(orchestrator(ip, ports, shodan_key, concurrency))
