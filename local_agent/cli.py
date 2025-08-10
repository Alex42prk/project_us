import typer
import subprocess
import sys
import socket
import threading
from typing import Optional

app = typer.Typer(help="Local Agent CLI (start, tunnel)")

@app.command()
def start(config: str = "config.yaml"):
    """
    Запуск локального агента с конфигом.
    """
    typer.echo(f"[CLI] Запуск агента с {config}")
    # запускаем модуль agent_core как модуль python
    subprocess.run([sys.executable, "-m", "agent_core", config])

@app.command()
def tunnel(
    remote_host: str,
    remote_port: int = 9000,
    local_port: int = 8080,
    key: str = "secret123",
    bind_addr: str = "0.0.0.0",
):
    """
    Локальный TCP-туннель: local_port -> remote_host:remote_port с handshake-ключом.
    """
    typer.echo(f"[CLI] Туннель {bind_addr}:{local_port} -> {remote_host}:{remote_port} (key={key})")

    def forward(source, destination):
        try:
            while True:
                data = source.recv(4096)
                if not data:
                    break
                destination.sendall(data)
        except Exception:
            pass
        finally:
            try:
                source.close()
            except Exception:
                pass
            try:
                destination.close()
            except Exception:
                pass

    def handle_client(client_socket):
        try:
            remote_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            remote_socket.connect((remote_host, remote_port))
            # Handshake (send key + newline)
            remote_socket.sendall(key.encode() + b"\n")
            t1 = threading.Thread(target=forward, args=(client_socket, remote_socket), daemon=True)
            t2 = threading.Thread(target=forward, args=(remote_socket, client_socket), daemon=True)
            t1.start(); t2.start()
            t1.join(); t2.join()
        except Exception as e:
            typer.echo(f"[TUNNEL] Connection error: {e}")
        finally:
            try:
                client_socket.close()
            except Exception:
                pass

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((bind_addr, local_port))
    server.listen(8)
    try:
        typer.echo(f"[TUNNEL] Listening on {bind_addr}:{local_port}")
        while True:
            client_sock, addr = server.accept()
            typer.echo(f"[TUNNEL] Client {addr} connected")
            threading.Thread(target=handle_client, args=(client_sock,), daemon=True).start()
    except KeyboardInterrupt:
        typer.echo("[TUNNEL] Stopped by user")
    finally:
        server.close()

def main():
    app()

if __name__ == "__main__":
    main()
