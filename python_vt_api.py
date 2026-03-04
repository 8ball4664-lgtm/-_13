import os
import requests
import json
from datetime import datetime

# ======================
# НАСТРОЙКИ
# ======================

# Получаем API ключ из переменной окружения
API_KEY = os.getenv("VT_API_KEY")
FILE_HASH = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
LOG_FILE = "vt_scan_log.json"

if not API_KEY:
    raise ValueError("API ключ не найден! Установите переменную окружения VT_API_KEY.")

# Выполнение запроса к API
url = f"https://www.virustotal.com/api/v3/files/{FILE_HASH}"
headers = {"x-apikey": API_KEY}

print("Отправка запроса к VirusTotal API...")
response = requests.get(url, headers=headers)

# Создаем запись для лога
log_entry = {
    "timestamp": datetime.now().isoformat(),
    "file_hash": FILE_HASH,
    "status_code": response.status_code
}

if response.status_code == 200:
    data = response.json()

    print("\n✅ Запрос выполнен успешно!")
    print("\n📄 JSON ответ:")
    print(json.dumps(data, indent=2, ensure_ascii=False))

    # Выводим статистику
    stats = data["data"]["attributes"]["last_analysis_stats"]
    print("\n📊 Статистика сканирования файла:")
    print(f"Вредоносных детектов: {stats['malicious']}")
    print(f"Подозрительных: {stats['suspicious']}")
    print(f"Безопасных: {stats['harmless']}")
    print(f"Неопределенных: {stats['undetected']}")

    # Добавляем результаты в лог
    log_entry["scan_results"] = stats
    log_entry["status"] = "success"

else:
    print(f"\n❌ Ошибка: {response.status_code}")
    print(response.text)
    log_entry["error"] = response.text
    log_entry["status"] = "failed"

# Сохраняем в JSON лог-файл
try:
    # Читаем существующие логи
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            logs = json.load(f)
    else:
        logs = []

    # Добавляем новую запись
    logs.append(log_entry)

    # Сохраняем в файл
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)

    print(f"\n📝 Лог сохранен в файл: {LOG_FILE}")

except Exception as e:
    print(f"\n⚠️ Ошибка при сохранении лога: {e}")