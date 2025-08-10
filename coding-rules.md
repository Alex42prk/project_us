# Правила разработки для проекта

## Общие принципы

### Использование структур данных
- **ВСЕГДА используй `set()` для коллекций уникальных элементов** - это помогает избежать дублирования и ускоряет поиск
- Примеры правильного использования:
  ```python
  # ✅ Правильно
  blocked_services = set()
  current_services = set(self.services.keys())
  reference_services = set(reference.get("services", []))
  
  # ❌ Неправильно
  blocked_services = []
  current_services = list(self.services.keys())
  ```

### Логирование
- Используй `self.logger` вместо глобального `logger`
- Добавляй эмодзи для наглядности: 🔧 🧠 📋 📖 ⚡ 👁️ ✅ ❌ ⚠️
- Обрезай длинные сообщения: `message[:200]...`

### Обработка ошибок
- Всегда используй try-except для внешних вызовов
- Логируй ошибки с контекстом
- Возвращай булевые значения для статусных методов

### Асинхронность
- Используй `async/await` для I/O операций
- Добавляй `await asyncio.sleep()` в циклы для предотвращения блокировки
- Группируй задачи через `asyncio.gather()`

### Конфигурация
- Храни настройки в JSON/YAML файлах
- Используй Path() для работы с файлами
- Создавай директории через `Path().mkdir(parents=True, exist_ok=True)`

### База данных
- Всегда закрывай соединения в finally или используй контекстные менеджеры
- Используй параметризованные запросы для безопасности
- Создавай индексы для часто используемых полей

## Специфичные для NIKA

### ЛОМ (Logic Object Manager)
- ЛОМ - центральный координатор, все агенты работают через него
- TinyLlama - мозги ЛОМ для принятия решений
- RAG система для поиска решений в базе знаний

### Мониторинг
- Отслеживай тригерные фразы в чатах
- Логируй все критические события
- Используй уровни: INFO, WARNING, ERROR, CRITICAL

### Сервисы
- Проверяй доступность через порты
- Группируй сервисы по критичности
- Реализуй graceful shutdown для всех процессов

## Примеры кода

### Правильная инициализация класса
```python
class MyClass:
    def __init__(self):
        # Настройка логгера
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Используй set() для уникальных коллекций
        self.blocked_items = set()
        self.active_services = set()
        
        # Инициализация
        self.init_directories()
        self.init_database()
```

### Правильная проверка сервисов
```python
def check_services(self):
    current_services = set(self.services.keys())
    expected_services = set(['ollama', 'qdrant', 'api'])
    
    missing = expected_services - current_services
    extra = current_services - expected_services
    
    if missing:
        self.logger.warning(f"⚠️ Отсутствуют сервисы: {missing}")
    if extra:
        self.logger.info(f"ℹ️ Дополнительные сервисы: {extra}")
```

### Правильная работа с RAG
```python
async def analyze_with_rag(self, query: str):
    try:
        from backend.lom_rag_system import get_lom_rag_system
        rag_system = get_lom_rag_system()
        
        result = await rag_system.chat_with_tinyllama(query)
        self.logger.info(f"RAG ответ: {result[:200]}...")
        return result
        
    except Exception as e:
        self.logger.error(f"Ошибка RAG: {e}")
        return None
```

## Контрольный список перед коммитом

- [ ] Используется `set()` для уникальных коллекций
- [ ] Все логи используют `self.logger`
- [ ] Добавлены эмодзи в логи
- [ ] Обработаны все исключения
- [ ] Закрыты все соединения с БД
- [ ] Добавлены docstring для методов
- [ ] Проверена работа с async/await
- [ ] Тестирована интеграция с TinyLlama/RAG
