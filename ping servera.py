import subprocess
from datetime import datetime
import time
import smtplib
from email.mime.text import MIMEText

serveri = {
    "web-server": "192.168.2.20",
    "db-server": "192.168.2.100",
    "google": "google.com",
    "dns": "8.8.8.8",
    "nepostojeci": "192.168.99.99"
}

def posalji_alert(server, ip):
    msg = MIMEText(f"UPOZORENJE: {server} ({ip}) je OFFLINE!")
    msg["Subject"] = f"[ALERT] {server} je OFFLINE"
    msg["From"] = "zeljko.tripcevski@mtc.co.rs"
    msg["To"] = "zeljko.tripcevski@aol.com"
    
    try:
        smtp = smtplib.SMTP("mail.mts.rs", 587)
        smtp.starttls()
        smtp.login("zeljko.tripcevski@mtc.co.rs", "Mia.0821!*")
        smtp.send_message(msg)
        smtp.quit()
        print(f"Alert poslat za {server}")
    except Exception as e:
        print(f"Greška pri slanju mejla: {e}")

def proveri_server(ime, ip):
    try:
        rezultat = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            timeout=5,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        
        vreme = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if rezultat.returncode == 0 and "TTL=" in rezultat.stdout:
            status = f"[ONLINE] {ime} ({ip})"
        else:
            status = f"[OFFLINE] {ime} ({ip})"
            posalji_alert(ime, ip)
            
    except subprocess.TimeoutExpired:
        status = f"[TIMEOUT] {ime} ({ip}) - ne odgovara"
    except Exception as e:
        status = f"[GREŠKA] {ime} ({ip}) - {e}"
    
    print(status)
    
    fajl = open("log.txt", "a", encoding="utf-8")
    fajl.write(f"{vreme} | {status}\n")
    fajl.close()

while True:
    print(f"\nProvera: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 40)
    
    for ime, ip in serveri.items():
        proveri_server(ime, ip)
    
    print("-" * 40)
    print("Sledeca provera za 60 sekundi... (CTRL+C za stop)")
    time.sleep(60)
