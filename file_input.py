import os
import pandas as pd
from typing import List, Tuple
from utils import validate_file_path, read_file_columns, read_data_from_file, get_graph_data_directory

def select_columns(file_path: str) -> Tuple[int, int, List[str]]:
    """Позволяет пользователю выбрать столбцы для осей X и Y"""
    try:
        #Читаем информацию о файле
        file_info = read_file_columns(file_path)
        columns = file_info['columns']
        preview = file_info['preview']
        shape = file_info['shape']

        print(f"\n Файл: {os.path.basename(file_path)}")
        print(f"Размер: {shape[0]} строк, {shape[1]} столбцов")
        print("\n Столбцы в файле:")

        for i, column in enumerate(columns):
            print(f"{i+1:2d}. {column}")

        # Показываем предпросмотр данных
        print("\n Предпросмотр данных (первые 3 строки):")

        col_widths = []
        for i, column in enumerate(columns):
            # Минимальная ширина - длина названия столбца
            col_width = len(str(column)) + 2
            col_widths.append(col_width)

        # Заголовок таблицы
        header_line1 = "       |"
        header_line2 = "Строка |"

        for i, column in enumerate(columns):
            col_num = i + 2
            header_line1 += f"{col_num:^{col_widths[i]}} |"
            header_line2 += f" {str(column):^{col_widths[i]}} |"
        print(header_line1)
        print(header_line2)

        # Разделительная линия
        separator = "-"*len(header_line1)
        print(separator)

        # Данные строк
        for row_num, row in enumerate(preview, 1):
            row_str = f"{row_num:6} |"
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    cell_str = str(cell) if cell is not None else "NaN"
                    if len(cell_str) > col_widths[i] - 2:
                        cell_str = cell_str[:col_widths[i] - 5] + "..."
                    row_str += f" {cell_str:<{col_widths[i]}} |"
            print(row_str)

       

        # Выбор столбца для оси X
        print(f"\n Выберите столбец для оси X (1-{len(columns)}):")
        while True:
                try:
                    x_choice = input("Номер столбца для оси X: ").strip()
                    if not x_choice.isdigit():
                        print("Введите число!")
                        continue

                    x_column = int(x_choice) - 1
                    if 0 <= x_column < len(columns):
                        break
                    else:
                        print(f" Введите число от 1 до {len(columns)}")
                except (EOFError, KeyboardInterrupt):
                    return -1, -1, []
        print(f"\n Выберите столбец для оси Y (1-{len(columns)}), кроме {x_column+1}:")
        while True:
                try:
                    y_choice = input("Номер столбца для оси Y: ").strip()
                    if not y_choice.isdigit():
                        print("❌ Введите число!")
                        continue
                
                    y_column = int(y_choice) - 1
                    if 0 <= y_column < len(columns) and y_column != x_column:
                        break
                    elif y_column == x_column:
                        print("❌ Ось Y не может совпадать с осью X!")
                    else:
                        print(f"❌ Введите число от 1 до {len(columns)}")
                except (EOFError, KeyboardInterrupt):
                    return -1, -1, []

        print(f" Выбрано: X - {columns[x_column]}, Y - {columns[y_column]}")
        return x_column, y_column, columns
    except Exception as e:
        print(f"Ошибка при выборе столбцов: {e}")
        return -1, -1, []

def file_browser_input() -> str:
    """Простой файловый браузер для Linux"""
    print("\n=== Выбор файла ===")
    print("Доступные файлы в текущей директории:")
    
    graph_dir = get_graph_data_directory()
    current_dir = graph_dir
    files = [f for f in os.listdir(current_dir) if os.path.isfile(os.path.join(graph_dir, f))]
    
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

def file_data_input() -> Tuple[List[float], List[float], str, str]:
    """Ввод данных из файла с выбором столбцов"""
    print("\n=== Импорт данных из файла ===")
    print("Поддерживаемые форматы: CSV, Excel (.xlsx, .xls), TXT")
    
    file_path = file_browser_input()
    
    if not file_path:
        print("Отмена импорта данных")
        return [], [], "", ""
    
    try:
        # Выбираем столбцы
        x_column, y_column, all_columns = select_columns(file_path)
        if x_column == -1 or y_column == -1:
            print("Отмена выбора столбцов")
            return [], [], "", ""

        x_data, y_data, x_label, y_label = read_data_from_file(file_path, x_column, y_column)
        print(f"✅ Успешно загружено {len(x_data)} точек")
        print(f"📊 Файл: {os.path.basename(file_path)}")
        print(f"📍 Ось X: {x_label}")
        print(f"📍 Ось Y: {y_label}")
        
        return x_data, y_data, x_label, y_label
        
        
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return [], [], "", ""
