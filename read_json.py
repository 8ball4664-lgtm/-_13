import json
import os

# Ищем все JSON файлы в текущей папке
json_files = [f for f in os.listdir() if f.endswith('.json')]

if json_files:
    print("Найденные JSON файлы:")
    for i, file in enumerate(json_files):
        print(f"{i + 1}. {file}")

    # Берем первый файл
    filename = json_files[0]
    print(f"\nЧитаем файл: {filename}")

    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print("\nСодержимое:")
    print(json.dumps(data, indent=2, ensure_ascii=False))
else:
    print("JSON файлы не найдены в текущей папке")
    print(f"Текущая папка: {os.getcwd()}")