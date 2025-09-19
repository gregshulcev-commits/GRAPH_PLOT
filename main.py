#!/usr/bin/env python3
import sys
from data_input import manual_data_input
from file_input import file_data_input
from plotter import plot_graph, get_graph_labels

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
            x_data, y_data = manual_data_input()
        elif choice == 2:
            # Импорт из файла
            x_data, y_data = file_data_input()
        elif choice == 3:
            print("До свидания!")
            sys.exit(0)
        
        # Если есть данные для построения
        if x_data and y_data:
            print(f"\nГотово к построению: {len(x_data)} точек")
            
            # Получение меток и построение графика
            x_label, y_label, title = get_graph_labels()
            plot_graph(x_data, y_data, x_label, y_label, title)
        else:
            print("Нет данных для построения графика")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма завершена пользователем")
        sys.exit(0)
