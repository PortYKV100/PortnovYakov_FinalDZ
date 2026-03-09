## Команды управления
```bash
    ══════════════════════════════════════
    Команды проекта
    ══════════════════════════════════════
    make install        - установить зависимости
    make run-logs       - анализ Suricata логов
    make run-ip IP=x.x.x.x - проверить IP через VirusTotal
    make format         - форматировать код
    make clean          - удалить временные файлы
    make generate-logs  - сгенерировать тестовые логи
    ══════════════════════════════════════
```

## Переменные окружения

Внести изменения в `.env` для корректной работы:

VIRUS_TOTAL_API_KEY=your_api_key
TELEGRAM_TOKEN=8654842492:AAG92D-IsASMFPWzuExfvjMN56PC6_louEw
TELEGRAM_CHAT_ID=your_chat_id