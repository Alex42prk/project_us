
# Включение поддержки Python wheel в локальном агенте

## Зачем wheel-файлы?

* **Отказ от Docker** для локального клиента, чтобы не держать лишний слой.
* **Прямой доступ к системе и драйверам** — критично для работы с сетью и трафиком.
* **Удобство CI/CD** — можно быстро собирать, публиковать и обновлять.
* **Кроссплатформенность** — wheel работает на Windows, Linux, macOS, а также на многих ARM-устройствах.

---

## Как реализовать

1. Структурировать проект так, чтобы локальный агент был полноценным Python-пакетом с setup/pyproject.toml (Poetry предпочтительно).
2. В pyproject.toml описать зависимости, пакеты и entry points.
3. Добавить скрипты и команды для сборки wheel и публикации (через CI/CD).
4. Настроить документацию по установке wheel-файла на целевых устройствах.
5. Внедрить механизм обновления агента через pip install --upgrade из приватного реестра.
6. Опционально — создать helper-скрипт запуска, интегрирующий конфиг и логирование.

---

## Что добавить в роадмап локального клиента (этап 1.5)

* Подготовка проекта к сборке wheel-файла
* Автоматизация сборки и публикации в приватный репозиторий (GCP Artifact Registry или аналог)
* Документирование процесса установки wheel на разных ОС
* Тестирование обновлений через wheel без Docker

---

## Риски и меры

* **Совместимость wheel с архитектурой устройства:**
  Проверять таргеты wheel в CI, использовать универсальные колеса, либо строить для нужной платформы.

* **Безопасность доступа к приватному репозиторию:**
  Настроить аутентификацию и ограничения доступа.

---

!`Здесь важная информация: интеграция wheel-файлов как способа доставки локального агента позволит получить максимально гибкое, кроссплатформенное и производительное решение без излишних прослоек Docker.`

# Прототип локального агента в Python с упаковкой в wheel

---

### 1. Структура проекта

```
local_agent/
├── local_agent/
│   ├── __init__.py
│   ├── agent.py
│   └── config.py
├── pyproject.toml
└── README.md
```

---

### 2. Пример `pyproject.toml` для Poetry

```toml
[tool.poetry]
name = "local_agent"
version = "0.1.0"
description = "Local Agent for network monitoring and control"
authors = ["Милорд <milord@example.com>"]

[tool.poetry.dependencies]
python = "^3.9"
requests = "^2.31"  # пример для телеграм-бота или api-запросов

[tool.poetry.scripts]
local-agent = "local_agent.agent:main"

[build-system]
requires = ["poetry-core>=1.0.0"]
build-backend = "poetry.core.masonry.api"
```

---

### 3. Минимальный пример `local_agent/agent.py`

```python
import time
import logging
from local_agent.config import load_config

logger = logging.getLogger("local_agent")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def main():
    config = load_config()
    logger.info(f"Starting local agent with config: {config}")

    try:
        while True:
            # Здесь логика агента: мониторинг, управление, связь с сервером и телеграмом
            logger.info("Agent running...")
            time.sleep(5)
    except KeyboardInterrupt:
        logger.info("Agent stopped by user.")
```

---

### 4. Пример `local_agent/config.py`

```python
def load_config():
    # Заглушка для конфигурации, в реале читаем из файла или env
    return {
        "agent_id": "local001",
        "server_url": "https://remote-server/api",
        "telegram_bot_token": "YOUR_BOT_TOKEN_HERE",
    }
```

---

### 5. Сборка wheel и запуск

```bash
# В корне проекта
poetry build  # создаст dist/local_agent-0.1.0-py3-none-any.whl

# Установка wheel в среду
pip install dist/local_agent-0.1.0-py3-none-any.whl

# Запуск агента из консоли
local-agent
```

---

### 6. Дальнейшие шаги развития прототипа

* Добавить поддержку телеграм-бота для команд и обратной связи.
* Реализовать мониторинг сети (например, с помощью scapy или psutil).
* Встроить механизм обновления конфигурации и логирования.
* Добавить возможность дистанционного управления (через RAG или LLM).
* Покрыть тестами и сделать CI/CD для автоматической сборки и публикации wheel.

---

!`Здесь важная информация: этот прототип — основа для локального агента, легко расширяемый и переносимый благодаря wheel и Poetry.`

---

Давай начнём с кода для телеграм-бота в локальном агенте — он очень полезен для удалённого управления и мониторинга.

---

# Телеграм-бот в локальном агенте (Python)

---

### 1. Добавим зависимость в `pyproject.toml`

```toml
[tool.poetry.dependencies]
python = "^3.9"
requests = "^2.31"
python-telegram-bot = "^20.3"
```

---

### 2. Создаём модуль бота `local_agent/tg_bot.py`

```python
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logger = logging.getLogger("local_agent.tg_bot")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Привет, {user.first_name}! Я локальный агент. Чем могу помочь?"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Здесь можно вставить реальный статус агента
    await update.message.reply_text("Агент работает нормально.")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Команда не распознана. Используйте /start или /status.")

def run_bot(token: str):
    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler(None, unknown))  # на случай неизвестных команд

    logger.info("Запуск телеграм-бота...")
    app.run_polling()
```

---

### 3. Обновляем `agent.py` для запуска бота параллельно с основной логикой

```python
import asyncio
import logging
from local_agent.config import load_config
from local_agent import tg_bot

logger = logging.getLogger("local_agent")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

async def main():
    config = load_config()
    logger.info(f"Starting local agent with config: {config}")

    # Запуск телеграм-бота в отдельной задаче
    bot_task = asyncio.create_task(asyncio.to_thread(tg_bot.run_bot, config["telegram_bot_token"]))

    try:
        while True:
            logger.info("Agent running...")
            await asyncio.sleep(5)
    except asyncio.CancelledError:
        logger.info("Agent stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Agent interrupted by user.")
```

---

### 4. Как запустить

* Убедись, что в конфиге указан правильный токен телеграм-бота.
* Запусти команду:

```bash
local-agent
```

* В телеграме напиши боту `/start` и `/status` для проверки работы.

---

# Настройка CI/CD для автоматической сборки и публикации wheel

---

### 1. Пример `.github/workflows/build_publish.yml` для GitHub Actions

```yaml
name: Build and Publish

on:
  push:
    branches: [main]

jobs:
  build_publish:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.9"

      - name: Install Poetry
        run: |
          python -m pip install --upgrade pip
          pip install poetry

      - name: Build package
        run: poetry build

      - name: Publish to PyPI
        env:
          POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_API_TOKEN }}
        run: poetry publish --username __token__ --password $POETRY_PYPI_TOKEN_PYPI
```

---

### 2. Что делать дальше

* Создать токен API на PyPI (или в вашем Artifact Registry).
* Добавить секрет `PYPI_API_TOKEN` в настройки репозитория GitHub.
* При пуше в `main` будет автоматически собираться wheel и публиковаться.

---

!`Здесь важная информация: интеграция телеграм-бота в локальный агент даёт удобный интерфейс управления, а CI/CD гарантирует быстрый и надёжный деплой обновлений в wheel.`

---
