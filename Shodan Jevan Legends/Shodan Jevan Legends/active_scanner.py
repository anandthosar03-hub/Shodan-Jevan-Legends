import asyncio
import socket
from typing import List, Dict, Any

async def tcp_connect(ip: str, port: int, timeout: float = 3.0) -> Dict[str, Any]:
    result = {"ip": ip, "port": port, "open": False, "banner": ""}
    loop = asyncio.get_running_loop()
    try:
        fut = loop.run_in_executor(None, _blocking_connect_and_recv, ip, port, timeout)
        banner = await asyncio.wait_for(fut, timeout=timeout + 1)
        if banner is not None:
            result["open"] = True
            result["banner"] = banner
    except Exception:
        pass
    return result

def _blocking_connect_and_recv(ip: str, port: int, timeout: float):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((ip, port))
        try:
            s.settimeout(1.0)
            data = s.recv(1024)
            if data:
                return data.decode(errors="ignore").strip().replace("\n", " | ")
        except Exception:
            return ""
    except Exception:
        return None
    finally:
        try:
            s.close()
        except Exception:
            pass
    return ""

async def scan_ports(ip: str, ports: List[int], concurrency: int = 200, timeout: float = 3.0):
    sem = asyncio.Semaphore(concurrency)
    results = []

    async def worker(p):
        async with sem:
            return await tcp_connect(ip, p, timeout=timeout)

    tasks = [asyncio.create_task(worker(p)) for p in ports]
    for t in asyncio.as_completed(tasks):
        res = await t
        results.append(res)
    return results
