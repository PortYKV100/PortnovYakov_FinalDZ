PYTHON = uv run python

LOG_FILE = data/suricata_logs.json

.PHONY: help install run-logs run-ip format clean generate-logs

help:
	@echo "══════════════════════════════════════"
	@echo "Команды проекта"
	@echo "══════════════════════════════════════"
	@echo "make install        - установить зависимости"
	@echo "make run-logs /path/log - анализ Suricata логов"
	@echo "make run-ip IP=x.x.x.x - проверить IP через VirusTotal"
	@echo "make clean          - удалить временные файлы"
	@echo "══════════════════════════════════════"

install:
	uv sync

run-logs:
	$(PYTHON) main.py --logs $(LOG_FILE)

run-ip:
	@if [ -z "$(IP)" ]; then \
		echo "Usage: make run-ip IP=8.8.8.8"; \
		exit 1; \
	fi
	$(PYTHON) main.py --ip $(IP)

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	find . -type d -name "__pycache__" -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	rm -f report.csv
	rm -f top_ips.png