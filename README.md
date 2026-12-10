

---

## Быстрая навигация

| Раздел | Что внутри | Ссылка |
| :--- | :--- | :--- |
| **Быстрый старт ИИ** | «Универсальный разведчик» + системные промпты под каждую модель | [prompts/00-quick-start.md](prompts/00-quick-start.md) |
| **Промпты: Web** | Аудит исходников, HTTP-логика, проверка конфигураций | [prompts/01-web.md](prompts/01-web.md) |
| **Промпты: Crypto** | Классика, XOR, RSA, AES, PRNG, скрипты проверки | [prompts/02-crypto.md](prompts/02-crypto.md) |
| **Промпты: Reverse** | Разбор Ghidra/IDA, деобфускация, Z3 | [prompts/03-reverse.md](prompts/03-reverse.md) |
| **Промпты: Pwn** | Анализ `checksec`, бинарной логики и защиты памяти | [prompts/04-pwn.md](prompts/04-pwn.md) |
| **Промпты: Forensics & Stego** | PCAP, дампы, логи, LSB, аудио | [prompts/05-forensics-stego.md](prompts/05-forensics-stego.md) |
| **Промпты: OSINT / GEOINT** | Фото-геолокация, поиск по РФ и миру | [prompts/06-osint-geoint.md](prompts/06-osint-geoint.md) |
| **Промпты: Misc / PPC** | Сокеты, песочницы, автоматизация | [prompts/07-misc-ppc.md](prompts/07-misc-ppc.md) |
| **Промпты: Доработка** | Починка кода по ошибке, кросс-проверка, переформулировка | [prompts/08-debug-and-bypass.md](prompts/08-debug-and-bypass.md) |
| **Свои промпты** | Шаблон и инструкция для проверенных личных промптов | [my-prompts/README.md](my-prompts/README.md) |
| **Гайды с примерами** | Пошаговые примеры по инструментам (Web, Crypto, Rev, Pwn, Forensics, OSINT) | [guides/web-tools.md](guides/web-tools.md) |
| **Python-шаблоны** | Готовые заготовки скриптов под быстрый запуск | [templates/web_requests.py](templates/web_requests.py) |
| **Каталог инструментов** | Сводный список ссылок (включая базу из Kseen715/ctf) | [tools-catalog.md](tools-catalog.md) |

---

## Матрица: какая категория → какой ИИ

| Категория | Основной ИИ | Запасной ИИ | Почему так |
| :--- | :--- | :--- | :--- |
| **Crypto** | DeepSeek (Deep Thinking) | Qwen (QwQ) | Сильная математика и пошаговый разбор формул |
| **Reverse** | DeepSeek (Deep Thinking) | Qwen-Coder | Лучше читает C-псевдокод и логику проверок |
| **Pwn (анализ)** | DeepSeek (Deep Thinking) | Qwen-Coder | Точнее ищет ошибки работы с памятью и стеком |
| **Web (код/JS)** | Qwen (большой контекст) | DeepSeek | Вмещает крупные исходники и хорошо разбирает фронтенд |
| **Forensics / Stego** | Qwen | DeepSeek | Удобно загружать файлы и писать парсеры на Python |
| **OSINT (мир)** | Qwen (Deep Research) | DeepSeek (Search) | Многошаговый веб-поиск и сопоставление фактов |
| **OSINT (РФ/СНГ)** | Алиса (Яндекс) | GigaChat | Нативный поиск по рунету и русскоязычным источникам |
| **Misc / PPC** | Qwen-Coder | DeepSeek | Быстрая генерация алгоритмического кода и парсеров |
