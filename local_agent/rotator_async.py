import requests
import time
from itertools import cycle
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

def load_list(path):
    with open(path, encoding='utf-8') as f:
        return [l.strip() for l in f if l.strip()]

def fetch_url(url, ua, proxy, retries, log_file):
    headers = {'User-Agent': ua}
    proxy_dict = {'http': proxy, 'https': proxy}
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, headers=headers, proxies=proxy_dict, timeout=10, verify=False)
            log_line = f"[{resp.status_code}] {url} — UA: {ua[:30]}... via {proxy}"
            print(log_line)
            if log_file:
                with open(log_file, "a", encoding="utf-8") as lf:
                    lf.write(log_line + "\n")
            return True
        except Exception as e:
            print(f"⚠️ {url} attempt {attempt} failed: {e}")
    print(f"❌ {url} all retries failed")
    return False

def main(urls_file, ua_file, proxy_file, delay, retries, log_file, max_workers):
    urls = load_list(urls_file)
    uas = cycle(load_list(ua_file))
    proxies = cycle(load_list(proxy_file))

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = []
        for url in urls:
            ua = next(uas)
            proxy = next(proxies)
            futures.append(executor.submit(fetch_url, url, ua, proxy, retries, log_file))
            time.sleep(delay)

        for future in as_completed(futures):
            _ = future.result()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Multithreaded UA + Proxy Rotator")
    parser.add_argument("urls", help="File with URLs list")
    parser.add_argument("uas", help="File with User-Agent strings")
    parser.add_argument("proxies", help="File with proxies (host:port)")
    parser.add_argument("--delay", type=float, default=0.5, help="Delay between requests (s)")
    parser.add_argument("--retries", type=int, default=2, help="Retry attempts per URL")
    parser.add_argument("--log", help="Path to log file")
    parser.add_argument("--workers", type=int, default=5, help="Number of parallel threads")
    args = parser.parse_args()

    main(args.urls, args.uas, args.proxies, args.delay, args.retries, args.log, args.workers)
