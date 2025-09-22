import os
import pandas as pd
from typing import List, Tuple
from utils import validate_file_path, read_data_from_file, get_graph_data_directory

def file_browser_input() -> str:
    """Простой файловый браузер для Linux"""
    print("\n=== Выбор файла ===")
    print("Доступные файлы в текущей директории:")
    
    graph_dir = get_graph_data_directory()
    current_dir = graph_dir
    files = [f for f in os.listdir(current_dir) if os.path.isfile(f)]
    
    for i, file in enumerate(files, 1):
        print(f"{i}. {file}")
    
    print(f"{len(files) + 1}. Ввести абсолютный путь")
    
    try:
        choice = input("\nВыберите файл или введите путь: ").strip()
        
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(files):
                return os.path.join(current_dir, files[index])
            else:
                print("Неверный выбор!")
                return file_browser_input()
        else:
            # Пользователь ввел путь
            if validate_file_path(choice):
                return choice
            else:
                print("Файл не существует!")
                return file_browser_input()
                
    except (EOFError, KeyboardInterrupt):
        return ""

def file_data_input() -> Tuple[List[float], List[float]]:
    """Ввод данных из файла"""
    print("\n=== Импорт данных из файла ===")
    print("Поддерживаемые форматы: CSV, Excel (.xlsx, .xls), TXT")
    
    file_path = file_browser_input()
    
    if not file_path:
        print("Отмена импорта данных")
        return [], []
    
    try:
        x_data, y_data = read_data_from_file(file_path)
        print(f"Успешно загружено {len(x_data)} точек из файла: {os.path.basename(file_path)}")
        return x_data, y_data
        
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return [], []
