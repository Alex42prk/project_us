# ✅ Логируй как профи: что не так с print() и как писать логи правильно

## Логирование — это не принт.
Даже опытные иногда делают print("here") вместо нормального лога.
А потом жалуются, что не могут отловить баг в проде.
Разберём, как делать грамотный лог — от простого до кастомных хендлеров.

### Базовая настройка логов
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Приложение запущено")
➡️ basicConfig — быстрый старт, но на проде лучше не использовать без настройки формата и ротации.

📎 Форматирование и уровни
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

## 🟢 Уровни логов:

🟢 DEBUG — для отладки
🟢 INFO — обычные события
🟢 WARNING — что-то не так, но программа работает
🟢 ERROR — ошибка, но система не упала
🟢 CRITICAL — всё очень плохо

### 💥 Почему не print()?
print("User created")      # Не видно в логах, не управляется
logging.info("User created")  # Можно записать в файл, фильтровать, форматировать
➡️ print в проде — это как кидать бумажки в окно и надеяться, что их кто-то увидит.

 📦 Запись логов в файл
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s — %(levelname)s — %(message)s'
)
➡️ Теперь все логи сохраняются в файл app.log.

### 🔄 Ротация логов

Когда файл app.log разрастается до гигабайтов, нужна ротация:
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('app.log', maxBytes=2000000, backupCount=5)
logging.basicConfig(
    handlers=[handler],
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
➡️  Лог будет сбрасываться после 2MB, хранится 5 архивов — не забьёт диск.

### 🎯 Практика: логируем ошибки
try:
    1 / 0
except ZeroDivisionError as e:
    logging.exception("Произошло деление на ноль")
➡️ logging.exception() пишет traceback — удобно для отладки.

### 🧪 Кастомный логгер для проекта
logger = logging.getLogger("myproject")
logger.setLevel(logging.DEBUG)
➡️ Можно создать разные логгеры для разных модулей, задавать свои хендлеры, уровни и фильтры.

## 💡 Запомни:

🟢 Никогда не логируй пароли, токены и чувствительные данные
🟢 Используй logger.exception() внутри except
🟢 Разделяй уровни: не пиши error там, где warning

🔥 Логируй как профи: что не так с `print()` и как писать логи правильно

Логирование — это как чёрный ящик самолёта: пока всё работает, про него не думаешь. Но когда что-то ломается, без него — катастрофа.
И да, print() — это не логирование, даже если вы очень его любите.


 🧱 Почему не print()?

🟢 print() не умеет разделять уровни сообщений (ошибка или просто инфо)
🟢 Его нельзя легко перенаправить в файл или на удалённый сервер
🟢 В продакшене вы не сможете отследить проблему, если логи разбросаны по консоли

 📌 Базовое логирование
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Приложение запущено")
📎 basicConfig быстро включит логирование, но на продакшене лучше задавать формат и место хранения.

 🎯 Уровни логов

🟢 DEBUG — детальная отладка
🟢INFO — обычная информация
🟢 WARNING — что-то подозрительное
🟢ERROR — ошибка, но система ещё жива
🟢CRITICAL — всё очень плохо

 📦 Логи в файл
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s — %(levelname)s — %(message)s'
)
Теперь логи сохраняются в app.log с временем и уровнем.

 🔄 Ротация логов

Чтобы файл логов не вырос до гигабайтов:
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('app.log', maxBytes=2_000_000, backupCount=5)
logging.basicConfig(
    handlers=[handler],
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
📎 При достижении 2MB файл заменяется, и хранится 5 последних копий.

 🧪 Логируем ошибки с трассировкой
try:
    1 / 0
except ZeroDivisionError:
    logging.exception("Ошибка деления на ноль")
➡️logging.exception() автоматически добавляет traceback в лог.

💡 Запомни:

🟢 Не логируй пароли и токены
🟢 Разделяй уровни — не пиши error там, где warning
🟢 Настрой логи под продакшен заранее, а не когда уже горит

