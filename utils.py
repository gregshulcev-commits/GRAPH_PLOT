import os
import pandas as pd
from typing import List, Tuple, Dict

def get_graph_data_directory() -> str:
    """Возвращает путь к папке Graph в директории программы"""
    # Получаем директорию, где находится текущий скрипт
    script_dir = os.path.dirname(os.path.abspath(__file__))
    graph_dir = os.path.join(script_dir, "Graph")

    # Создаем папку, если она не существует
    if not os.path.exists(graph_dir):
        os.makedirs(graph_dir)
        print(f"Создана папка для данных: {graph_dir}. Работа с файлами только в этой папке.")
    
    return graph_dir

def validate_file_path(file_path: str) -> bool:
    """Проверяет существование файла"""
    return os.path.isfile(file_path)

def get_file_extension(file_path: str) -> str:
    """Возвращает расширение файла"""
    return os.path.splitext(file_path)[1].lower()

def read_file_columns(file_path: str) -> Dict[str, List[str]]:
    """Читает файл и возвращает названия столбцов и предпросмотр данных"""
    ext = get_file_extension(file_path)

    try:
        if ext == '.csv':
            try:
                df = pd.read_csv(file_path)
            except:
                try:
                    df = pd.read_csv(file_path, sep=';')
                except:
                    try:
                        df = pd.read_csv(file_path, encoding='utf-8')
                    except:
                        df = pd.read_csv(file_path, encoding='cp1251')
        elif ext in ['.xlsx', '.xls']:
            try:
                df = pd.read_excel(file_path, engine='openpyxl')
            except:
                df = pd.read_excel(file_path, engine='openpyxl', dtype=str)
        elif ext == '.txt':
            try:
                df = pd.read_csv(file_path, delim_whitespace=True)
            except:
                df = pd.read_csv(file_path, sep='\t')
        else:
            raise ValueError(f"Неподдерживаемый формат файла: {ext}")

        if df.empty:
                raise ValueError("Файл пустой")

        # Преобразуем названия столбцов в строки (на случай, если они числа)
        columns = [str(col) for col in df.columns.tolist()]

        # Предпросмотр данных (первые 3 строки)
        preview_data = []
        for i in range(min(3, len(df))):
            row = []
            for col in df.columns:
                value = df.iloc[i][col]
                # Преобразуем значения в строки, ограничиваем длину
                if pd.isna(value):
                    row.append("NaN")
                elif hasattr(value, 'result'): # Если формула
                    try:
                        row.append(str(value.result()))
                    except:
                        row.append(str(value))
                else:
                    row.append(str(value)[:20]) # Ограничиваем длину для вывода
            preview_data.append(row)

        return {
                'columns': columns,
                'preview': preview_data,
                'shape': df.shape
            }

    except Exception as e:
        raise ValueError(f"Ошибка чтения файла: {e}")

def read_data_from_file(file_path: str, x_column: int = 0, y_column: int = 1) -> Tuple[List[float], List[float], List[str]]:
    """Читает данные из файла различных форматов для выбранных столбцов"""
    ext = get_file_extension(file_path)
    

    try:
        if ext == '.csv':
            try:
                df = pd.read_csv(file_path)
            except:
                try:
                    df = pd.read_csv(file_path, sep=';')
                except:
                    try:
                        df = pd.read_csv(file_path, encoding='utf-8')
                    except:
                        df = pd.read_csv(file_path, encoding='cp1251')
        elif ext in ['.xlsx', '.xls']:
            try:
                df = pd.read_excel(file_path, engine='openpyxl')
            except:
                df = pd.read_excel(file_path, engine='openpyxl', dtype=str)
        elif ext == '.txt':
            try:
                df = pd.read_csv(file_path, delim_whitespace=True)
            except:
                df = pd.read_csv(file_path, sep='\t')
        else:
            raise ValueError(f"Неподдерживаемый формат файла: {ext}")

        
        if df.empty:
            raise ValueError("Файл пустой")

        # Предполагаем, что первые два столбца - X и Y
        if len(df.columns) < 2:
            raise ValueError("Файл должен содержать как минимум два столбца данных")
        
        if x_column >= len(df.columns) or y_column >= len(df.columns):
            raise ValueError("Выбранные столбцы не существуют")
        
        # Получаем названия стобцов для меток осей
        column_names = df.columns.tolist()
        x_label = str(column_names[x_column])
        y_label = str(column_names[y_column])

        # Извлекаем данные из выбранных столбцов
        x_data = df.iloc[:, x_column].dropna().tolist()
        y_data = df.iloc[:, y_column].dropna().tolist()

        # Проверяем, что данные числовые
        try:
            x_data = []
            y_data = []

            for i in range(len(df)):
                try:
                    x_val = df.iloc[i, x_column]
                    y_val = df.iloc[i, y_column]

                    # Пропускаем пустые значения
                    if pd.isna(x_val) or pd.isna(y_val) or str(x_val).strip() == '' or str(y_val).strip() == '':
                        print(f"Обнаружена пустая ячейка в строке {i+1}. Чтение остановлено.")
                        break

                    # Преобразуем в строку и очищаем от лишних символов
                    x_str = str(x_val).strip().replace(',', '.')
                    y_str = str(y_val).strip().replace(',', '.')

                    if x_str.startswith('='):
                        print("Столбец содержит формулу")
                        continue
                    if y_str.startswith('='):
                        print("Столбец содержит формулу")
                        continue

                    # Попробуем преобразовать в float
                    x_float = float(x_str)
                    y_float = float(y_str)

                    x_data.append(x_float)
                    y_data.append(y_float)

                except (ValueError, TypeError):
                # Пропускаем строки с нечисловыми данными
                    continue
            if len(x_data) == 0:
                raise ValueError("Не найдено числовых данных в выбранных столбцах")

        except ValueError:
              raise ValueError("Данные в выбранных столбцах должны быть числовыми")

        if len(x_data) != len(y_data):
            raise ValueError("Количество данных в столбцах не совпадает")

        return x_data, y_data, x_label, y_label
        
    except Exception as e:
        raise ValueError(f"Ошибка чтения файла: {e}")
