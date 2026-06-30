#!/usr/bin/env python3
"""Serwer dla strony Dziennik 29 — dostępny w sieci lokalnej.

Uruchom:   python3 serve.py        (domyślnie port 8000)
           python3 serve.py 9000   (własny port)

Następnie wejdź z dowolnego urządzenia w tej samej sieci pod adres
wypisany poniżej (http://TWOJE-IP:8000).
"""
import http.server
import socket
import sys
import os

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # cicho


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))   # nie wysyła danych, tylko ustala interfejs
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


if __name__ == "__main__":
    ip = lan_ip()
    httpd = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("=" * 48)
    print("  Dziennik 29 — serwer wystartowany")
    print("=" * 48)
    print(f"  Na tym komputerze:   http://localhost:{PORT}")
    print(f"  W sieci lokalnej:    http://{ip}:{PORT}")
    print("=" * 48)
    print("  Zatrzymanie: Ctrl+C")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nSerwer zatrzymany.")
