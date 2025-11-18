import socket

def port_scanner(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            s.connect((ip, port))
            print(f"[+] Port {port} is OPEN on {ip}")
    except:
        print(f"[-] Port {port} is CLOSED on {ip}")

if __name__ == "__main__":
    ip = "127.0.0.1"   # change to your target (only if you own it)
    for port in range(45, 55):
        port_scanner(ip, port)
