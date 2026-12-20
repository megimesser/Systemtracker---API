import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv()          # .env einlesen, Shell hat Vorrang (override=False)

DISK = BASE_DIR / "Systemtracker" / "disk.json"

DISK_DATA = BASE_DIR / "data" / "disk.json"
RAM_DATA = BASE_DIR / "data" / "ram.json"
UPTIME_DATA = BASE_DIR / "data" / "uptime.json"
DOCKER_DATA = BASE_DIR / "data" / "docker.json"
TEMP_DATA = BASE_DIR / "data" / "temp.json"
JOURNAL_DATA = BASE_DIR / "data" / "journal.json"
MEM_DATA = BASE_DIR / "data" / "mem.json"
CPU_DATA = BASE_DIR / "data" / "cpu.json"
HOST_DATA = BASE_DIR / "data" / "host.json"

COUNTER_DATA = BASE_DIR / "data" / "counter.json"


load_dotenv(BASE_DIR / ".env")

# Gleiche Namen wie in compose.yaml und .github/workflows/pipeline.yml
DATABASE_USER = os.getenv("DATABASE_USER")
DATABASE_PW = os.getenv("DATABASE_PW")
DATABASE_DB = os.getenv("DATABASE_DB")
DB_BIND_IP = os.getenv("DB_BIND_IP", "192.168.178.30")   # Produktion: raspi-2
DATABASE_PORT = int(os.getenv("DATABASE_PORT", "5433"))
 
#Befehlskette 
# Diese Befehlskette sollen beim Aufruf des Systemtrackers alle durchgeführt werden 
