## Команды управления
```bash
    ══════════════════════════════════════
    Команды проекта
    ══════════════════════════════════════
    make install        - установить зависимости
    make run-logs /path/log - анализ Suricata логов (базово используется путь `data/suricata_logs.json`)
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

### Для получени `TELEGRAM_CHAT_ID`
    1. Вызовите бота - `https://t.me/NetThreatDetectBot`
    2. Напишите ему сообщение
    3. Данное сообщение перешлите в `@Getmyid_bot`
    4. Полученный числовой номер добавить в параметр `TELEGRAM_CHAT_ID`

### Для получени `VIRUS_TOTAL_API_KEY`
    1. Перейдите - [Virus Total](https://www.virustotal.com/gui/home/upload)
    2. Создайте учётную запись
    3. Получите Ваш API ключ
    4. Полученный ключ добавить в параметр `VIRUS_TOTAL_API_KEY`