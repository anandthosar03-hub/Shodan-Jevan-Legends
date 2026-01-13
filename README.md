

# 🔍 Shodan Jevan Legends

An **asynchronous network reconnaissance and OSINT enrichment toolkit** built in Python that combines **fast port scanning**, **service detection**, and **Shodan intelligence** into a modular, extensible framework.

This project is designed for **authorized security testing, red teaming labs, and cybersecurity research**.

---

## 🚀 Features

✔ Ultra-fast asynchronous port scanning  
✔ IPv4 network scanning support  
✔ Shodan OSINT enrichment (real-world exposure data)  
✔ Modular scanner orchestration  
✔ CLI-based execution  
✔ JSON-based result storage  
✔ Clean and extensible architecture  
✔ Linux & Windows installation scripts  

---

## 🧠 How It Works

1. Performs **active port scanning** using async sockets  
2. Identifies **open ports and services**  
3. Enriches discovered hosts using **Shodan API**  
4. Stores structured scan results locally  
5. Orchestrates scanning workflow via a central controller  

---

## 📂 Project Structure

portscan_toolkit/
│
├── cli.py                          # Command-line interface
├── requirements.txt                # Python dependencies
├── pyproject.toml                  # Project metadata
├── .env.example                    # Environment variables template
│
├── portscan/
│ ├── active_scanner.py             # Async port scanner
│ ├── shodan_enricher.py            # Shodan intelligence integration
│ ├── orchestrator.py               # Scan workflow controller
│ ├── utils.py                      # Helper utilities
│ └── store.py                      # Result storage module
│
├── install_linux.sh                # Linux setup script
└── install_windows.ps1             # Windows setup script



---

## ⚙️ Requirements

- Python **3.9+**
- Shodan API Key
- Internet connectivity

---

## 🔐 Environment Setup

Create a `.env` file using the provided template:

```bash
cp .env.example .env

SHODAN_API_KEY=your_shodan_api_key_here

🪟 Windows Installation

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
OR
powershell -ExecutionPolicy Bypass -File install_windows.ps1

🐧 Linux Installation
git clone https://github.com/anandthosar03-hub/Shodan-Jevan-Legends.git
cd Shodan-Jevan-Legends
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
OR
chmod +x install_linux.sh
./install_linux.sh

▶️ Usage
python cli.py --target 192.168.1.1

📊 Output

Structured scan results

Port + service information

Shodan enrichment data

Stored locally using JSON


Cybersecurity • OSINT • Red Teaming • Research

