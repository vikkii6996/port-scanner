import socket
import argparse

def scan(host, ports):
    print(f"Scanning {host}...")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((host, port))
        status = "OPEN" if result == 0 else "closed"
        print(f"{host}:{port} — {status}")
        s.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP port scanner")
    parser.add_argument("host", help="Target host to scan")
    parser.add_argument("--ports", default="22,80,443,8080", help="Comma-separated ports")
    args = parser.parse_args()

    ports = [int(p) for p in args.ports.split(",")]
    scan(args.host, ports)