# PowerShell (Administrator)
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { Write-Error 'Python not found. Install it first.'; exit 1 }
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
Write-Host 'Installed. Set the SHODAN_API_KEY environment variable and run cli.py via the virtualenv.'
