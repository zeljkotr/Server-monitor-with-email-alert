import subprocess
from datetime import datetime
import time

serveri = {
    "web-server": "192.168.2.20",
    "db-server": "192.168.2.100",
    "google": "google.com",
    "dns": "8.8.8.8",
    "worktime": "192.168.2.56",
    "administrator": "192.168.2.111"
}

def proveri_server(ime, ip):
    try:
        rezultat = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            timeout=5,
            text=True
        )
        
        vreme = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if rezultat.returncode == 0 and "TTL=" in rezultat.stdout:
            status = f"[ONLINE] {ime} ({ip})"
        else:
            status = f"[OFFLINE] {ime} ({ip})"
            
    except subprocess.TimeoutExpired:
        status = f"[TIMEOUT] {ime} ({ip}) - ne odgovara"
    except Exception as e:
        status = f"[GREŠKA] {ime} ({ip}) - {e}"
    
    print(status)
    
    fajl = open("log.txt", "a", encoding="utf-8")
    fajl.write(f"{vreme} | {status}\n")
    fajl.close()

print(f"Provera: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("-" * 40)

for ime, ip in serveri.items():
    proveri_server(ime, ip)

print("-" * 40)
print("Log snimljen u log.txt")

# WHILE PETLJA — radi non-stop
while True:
    print(f"\nProvera: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 40)
    
    for ime, ip in serveri.items():
        proveri_server(ime, ip)
    
    print("-" * 40)
    print("Sledeca provera za 60 sekundi... (CTRL+C za stop)")
    time.sleep(60)  # čeka 60 sekundi
