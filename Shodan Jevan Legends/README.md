# Port Scanner Toolkit - Starter

Minimal starter toolkit combining active TCP port scanning with optional Shodan enrichment.

## Quickstart
1. Create a Python virtualenv:
   - Linux/macOS: `python3 -m venv .venv && source .venv/bin/activate`
   - Windows (PowerShell): `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
2. Install requirements:
   `pip install -r requirements.txt`
3. Set your Shodan API key (optional):
   `export SHODAN_API_KEY=your_key` (Linux/mac) or set env in PowerShell.
4. Run scanner:
   `python cli.py --ip 8.8.8.8 --ports 1-1024 --shodan $SHODAN_API_KEY --json results.json`

## Legal
Only scan IPs/networks you own or have explicit permission to test.
