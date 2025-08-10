# generate_files.py
urls = [
    "http://example.com",
    "http://httpbin.org/get",
    "https://api.github.com",
]

user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko)",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko)",
]

proxies = [
    "http://127.0.0.1:8080",
    "http://127.0.0.1:3128",
    "http://127.0.0.1:8000",
]

def write_list_to_file(filename, lines):
    with open(filename, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")

def main():
    write_list_to_file("urls.txt", urls)
    write_list_to_file("uas.txt", user_agents)
    write_list_to_file("proxies.txt", proxies)
    print("Файлы urls.txt, uas.txt и proxies.txt созданы в текущей папке.")

if __name__ == "__main__":
    main()
