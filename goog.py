import os

# تعريف الألوان لجعل الواجهة احترافية
GREEN = '\033[92m'
RED = '\033[91m'
CYAN = '\033[96m'
END = '\033[0m'

def show_banner():
    banner = f"""{CYAN}
  ________                              .___.__                
 /  _____/ __ _______ _______  ____   __| _/|__|____    ____  
/   \  ___|  |  \__  \\_  __ \/  _ \ / __ | |  \__  \  /    \ 
\    \_\  \  |  // __ \|  | \/  <_> ) /_/ | |  |/ __ \|   |  \
 \______  /____/(____  /__|   \____/\____ | |__(____  /___|  /
        \/           \/                  \/          \/     \/ 
             {GREEN}>> Guardian Security Tool v1.0 <<{CYAN}
    {END}"""
    print(banner)

def check_ip():
    show_banner()
    ip = input(f"{GREEN}Enter IP address to scan: {END}")
    print(f"[{CYAN}*{END}] Scanning {ip}...")
    
    # تنفيذ أمر البينغ بهدوء
    response = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
    
    if response == 0:
        print(f"{GREEN}[+] SUCCESS: {ip} is ONLINE!{END}")
    else:
        print(f"{RED}[-] FAILED: {ip} is OFFLINE!{END}")

if __name__ == "__main__":
    check_ip()
