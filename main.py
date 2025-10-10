#!/usr/bin/env python3
import sys
from data_input import manual_data_input
from file_input import file_data_input
from plotter import plot_graph, get_graph_labels

def confirm_or_edit_label(current_label: str, label_type: str) -> str:
    """Подтверждение или изменение названия оси"""
    print(f"\n Текущее название {label_type}: '{current_label}'")

    while True:
        try:
            new_label = input(f"Введите новое название {label_type} (Enter - оставить '{current_label}'): ").strip()

            # Если нажали Enter или пробел - оставляем текущее название
            if new_label == "":
                    print(f"Оставлено название: '{current_label}'")
                    return current_label
            # Если ввели только пробелы - оставляем текущее название

            if new_label.isspace():
                    print(f"Оставлено название: '{current_label}'")
                    return current_label

            # Если ввели новое название
            if new_label:
                    print(f"Новое название {label_type}: 'new_label'")
                    return new_label
        except (EOFError, KeyboardInterrupt):
            print(f"Оставлено название: '{current_label}'")
            return current_label

def show_menu() -> int:
    """Отображение главного меню"""
    print("\n" + "="*50)
    print("        ПРОГРАММА ДЛЯ ПОСТРОЕНИЯ ГРАФИКОВ")
    print("="*50)
    print("1. Ручной ввод данных")
    print("2. Импорт данных из файла")
    print("3. Выход")
    print("-"*50)
    
    while True:
        try:
            choice = input("Выберите опцию (1-3): ").strip()
            if choice in ['1', '2', '3']:
                return int(choice)
            else:
                print("Пожалуйста, выберите 1, 2 или 3")
        except (EOFError, KeyboardInterrupt):
            print("\nВыход из программы")
            sys.exit(0)

def main():
    """Основная функция программы"""
    print("Добро пожаловать в программу построения графиков!")
    
    while True:
        choice = show_menu()
        
        if choice == 1:
            # Ручной ввод
            x_data, y_data, x_errors, y_errors = manual_data_input()
            x_label = "X"
            y_label = "Y"
        elif choice == 2:
            # Импорт из файла
            x_data, y_data, x_errors, y_errors, x_label, y_label = file_data_input()
        elif choice == 3:
            print("До свидания!")
            sys.exit(0)
        
        # Если есть данные для построения
        if x_data and y_data:
            print(f"\nГотово к построению: {len(x_data)} точек")
            
            # Получение меток и построение графика
            x_label = confirm_or_edit_label(x_label, "оси Х")
            y_label = confirm_or_edit_label(y_label, "оси Y")
            title = get_graph_labels()
            plot_graph(x_data, y_data, x_errors, y_errors, x_label, y_label, title)
        else:
            print("Нет данных для построения графика")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма завершена пользователем")
        sys.exit(0)
