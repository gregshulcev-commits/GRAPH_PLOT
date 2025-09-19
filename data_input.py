from typing import List, Tuple

def manual_data_input() -> Tuple[List[float], List[float]]:
    """Ручной ввод данных с клавиатуры"""
    print("\n=== Ручной ввод данных ===")
    print("Вводите координаты точек в формате: x y")
    print("Для завершения ввода нажмите Enter")
    print("-" * 40)
    
    x_coords = []
    y_coords = []
    
    while True:
        try:
            data = input("Введите координаты (x y): ").strip()
            if not data:
                break
            
            parts = data.split()
            if len(parts) != 2:
                print("Ошибка: введите ровно два числа через пробел!")
                continue
            
            x = float(parts[0])
            y = float(parts[1])
            
            x_coords.append(x)
            y_coords.append(y)
            
            print(f"Добавлена точка: ({x}, {y})")
            
        except ValueError:
            print("Ошибка: введите числа в правильном формате!")
        except EOFError:
            print("\nЗавершение ввода...")
            break
    
    return x_coords, y_coords
