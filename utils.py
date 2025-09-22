import os
import pandas as pd
from typing import List, Tuple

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

def read_data_from_file(file_path: str) -> Tuple[List[float], List[float]]:
    """Читает данные из файла различных форматов"""
    ext = get_file_extension(file_path)
    
    try:
        if ext == '.csv':
            df = pd.read_csv(file_path)
        elif ext in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
        elif ext == '.txt':
            df = pd.read_csv(file_path, delim_whitespace=True)
        else:
            raise ValueError(f"Неподдерживаемый формат файла: {ext}")
        
        # Предполагаем, что первые два столбца - X и Y
        if len(df.columns) < 2:
            raise ValueError("Файл должен содержать как минимум два столбца данных")
        
        x_data = df.iloc[:, 0].tolist()
        y_data = df.iloc[:, 1].tolist()
        
        return x_data, y_data
        
    except Exception as e:
        raise ValueError(f"Ошибка чтения файла: {e}")
