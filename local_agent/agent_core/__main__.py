import yaml
import subprocess
import socket
import platform
import sys
import uuid
from pathlib import Path

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def get_mac():
    mac_num = hex(uuid.getnode())[2:].upper()
    return ":".join(mac_num[i:i+2] for i in range(0, 12, 2))

def detect_environment(config):
    hostname = socket.gethostname()
    ip = get_ip()
    os_name = platform.system()
    mac = get_mac()

    print("=== ОПРЕДЕЛЕНИЕ ОКРУЖЕНИЯ ===")
    print(f"[INFO] Hostname: {hostname}")
    print(f"[INFO] IP: {ip}")
    print(f"[INFO] MAC: {mac}")
    print(f"[INFO] OS: {os_name}")
    print("==============================")

    for env_name, env in config.get("environments", {}).items():
        detect = env.get("detect", {})
        matched_rules = []

        if not detect.get("hostname") or detect["hostname"] == hostname:
            matched_rules.append("hostname")
        if not detect.get("ip_startswith") or ip.startswith(detect["ip_startswith"]):
            matched_rules.append("ip_startswith")
        if not detect.get("os") or detect["os"].lower() == os_name.lower():
            matched_rules.append("os")

        if len(matched_rules) == len(detect.keys()):
            print(f"[MATCH] Профиль '{env_name}' выбран. Совпавшие правила: {matched_rules}")
            return env_name, env

    return None, None

def main():
    if len(sys.argv) < 2:
        print("Usage: local-agent <config.yaml>")
        sys.exit(1)

    config_path = Path(sys.argv[1])
    if not config_path.exists():
        print(f"[ERROR] Config file not found: {config_path}")
        sys.exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    env_name, env_config = detect_environment(config)
    if not env_name:
        print("[ERROR] Не удалось определить окружение")
        sys.exit(1)

    print(f"[AGENT] Запускаю окружение: {env_name}")
    print(f"[AGENT] Слушаю {env_config['host']}:{env_config['port']} auth_key={env_config['auth_key']}")

    for script in env_config.get("bash_scripts", []):
        print(f"[BASH] Запускаю: {script}")
        try:
            subprocess.run(["bash", script], check=True)
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Скрипт {script} завершился с ошибкой {e.returncode}")

if __name__ == "__main__":
    main()
