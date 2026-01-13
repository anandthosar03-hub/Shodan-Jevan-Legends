import os
import typer
from portscan import orchestrator, utils

app = typer.Typer()

@app.command()
def scan(ip: str, ports: str = "1-1024", shodan: str = None, concurrency: int = 200, json_out: str = None, csv_out: str = None):
    """Run a scan for a single IP."""
    shodan_key = shodan or os.getenv("SHODAN_API_KEY")
    port_list = utils.parse_ports(ports)
    result = orchestrator.run_sync(ip, port_list, shodan_key, concurrency=concurrency)
    open_ports = [p for p in result['active'] if p.get('open')]
    typer.echo(f"Scan finished. Open ports: {len(open_ports)}")
    if json_out:
        from portscan import store
        store.save_json(json_out, result)
    if csv_out:
        from portscan import store
        store.save_csv(csv_out, result['ip'], result['active'])

if __name__ == '__main__':
    app()
