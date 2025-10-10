import matplotlib.pyplot as plt
from typing import List, Tuple, Optional

# Константы для размеров шрифтов (можно легко менять в одном месте)
FONT_SIZE_BASE = 16
FONT_SIZE_TITLE = 22
FONT_SIZE_AXES = 20
FONT_SIZE_TICKS = 16
FONT_SIZE_LEGEND = 16
FONT_SIZE_ANNOTATIONS = 14
FONT_WEIGHT_TITLE = 'bold'
FONT_WEIGHT_AXES = 'bold'

# Размеры figure
FIGURE_WIDTH = 11.69
FIGURE_HEIGHT = 8.27

def set_plot_style():
    """Устанавливает стиль графика с увеличенными шрифтами"""
    plt.rcParams.update({
        'font.size': FONT_SIZE_BASE,
        'axes.titlesize': FONT_SIZE_TITLE,
        'axes.labelsize': FONT_SIZE_AXES,
        'xtick.labelsize': FONT_SIZE_TICKS,
        'ytick.labelsize': FONT_SIZE_TICKS,
        'legend.fontsize': FONT_SIZE_LEGEND,
        'figure.titlesize': FONT_SIZE_TITLE + 2
    })

def get_errors_from_user(num_points: int) -> Tuple[List[float], List[float]]:
    """Запрос погрешностей"""
    print(f"\n=== Ввод погрешностей для {num_points} точек ===")
    print("Формат: dx dy (погрешности по X и Y через пробел)")
    print("Enter - нулевые погрешности для всех точек")
    print("0 0 - нулевые погрешности для конкретной точки")
    print("-" * 50)

    x_errors = []
    y_errors = []

    for i in range (num_points):
        while True:
            try:
                error_input = input(f"Погрешности для точки {i+1}: ").strip()
                
                # Если нажали Enter - нулевые погрешности для всех оставшихся
                if not error_input:
                    x_errors.extend([0.0] * (num_points - i))
                    y_errors.extend([0.0] * (num_points - i))
                    print(f"Установлены нулевые погрешности для оставшихся {num_points - i} точек")
                    return x_errors, y_errors
                parts = error_input.split()

                if len(parts) != 2:
                    print("Ошибка: введите ровно два числа (dx, dy)!")
                    continue

                dx = float(parts[0])
                dy = float(parts[1])

                if dx < 0 or dy < 0:
                    print("Ошибка: погрешности не могут быть отрицательными!")
                    continue

                x_errors.append(dx)
                y_errors.append(dy)
                break
            except ValueError:
                print("Ошибка: введите числа в правильном формате!")
            except (EOFError, KeyboardInterrupt):
                print("\nПрервано. Установлены нулевые погрешности.")
                x_errors.extend([0.0] * (num_points - i))
                y_errors.extend([0.0] * (num_points - i))
                return x_errors, y_errors
    return x_errors, y_errors


def plot_graph(x_data: List[float], y_data: List[float],
              x_errors: Optional[List[float]] = None,
              y_errors: Optional[List[float]] = None,
              x_label: str = "X", y_label: str = "Y", 
              title: str = "График по точкам") -> None:
    """Построение графика с увеличенными шрифтами"""
    
    if not x_data or not y_data:
        print("Нет данных для построения графика!")
        return
    
    # Проверяем, есть ли погрешности для отображения
    has_errors = (x_errors is not None and any(err != 0 for err in x_errors)) or \
                 (y_errors is not None and any(err != 0 for err in y_errors))
    try:
        # Устанавливаем стиль с увеличенными шрифтами
        set_plot_style()
        
        # Создаем figure с увеличенным размером
        fig = plt.figure(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))

        ax = fig.add_subplot(111)

        if has_errors:
            #С погрешностями
            ax.errorbar(x_data, y_data,
                        xerr = x_errors,
                        yerr=y_errors,
                        fmt='bo-', linewidth = 2, markersize = 8, alpha = 0.8,
                        capsize = 4, capthick = 1, elinewidth = 1,
                        label = "")
            print("Построен график с погрешностями измерений")
        else:
            # Без погрешностей 
            # Построение графика
            ax.plot(x_data, y_data, 'bo-', linewidth=3, markersize=12, 
                       alpha=0.8)
        
        # Подписи точек (только если точек не слишком много)
        '''if len(x_data) <= 15:
            for i, (x, y) in enumerate(zip(x_data, y_data)):
                ax.annotate(f'({x:.2f}, {y:.2f})', (x, y), 
    # Проверяем, есть ли погрешности для отображения
    has_errors = (x_errors is not None and any(err != 0 for err in x_errors)) or \
                 (y_errors is not None and any(err != 0 for err in y_errors))
                           textcoords="offset points", 
                           xytext=(0, 15), 
                           ha='center', 
                           fontsize=FONT_SIZE_ANNOTATIONS, 
                           alpha=0.9,
                           bbox=dict(boxstyle="round,pad=0.3", 
                                   facecolor="white", 
                                   alpha=0.7))'''
        
        # Настройки осей с увеличенными шрифтами
        ax.set_xlabel(x_label, fontsize=FONT_SIZE_AXES, 
                  fontweight=FONT_WEIGHT_AXES, labelpad=10)
        ax.set_ylabel(y_label, fontsize=FONT_SIZE_AXES, 
                  fontweight=FONT_WEIGHT_AXES, labelpad=5)
        ax.set_title(title, fontsize=FONT_SIZE_TITLE, 
                 fontweight=FONT_WEIGHT_TITLE, pad=15)
        
        # Сетка и легенда
        ax.grid(True, alpha=0.3, linestyle='--', linewidth=1)
        ax.legend(loc='best', framealpha=0.9)
        
        # Минимизируем отступы вокруг графика
        plt.tight_layout(pad=0.1)

        
        print("График построен успешно! Закройте окно для продолжения.")
        plt.show()
        
    except Exception as e:
        print(f"Ошибка при построении графика: {e}")

def get_graph_labels() -> tuple:
    """Получение меток для графика от пользователя"""
    try:
        # x_label = input("Введите название оси X: ").strip() or "X"
        # y_label = input("Введите название оси Y: ").strip() or "Y"
        title = input("Введите заголовок графика: ").strip() or "График по точкам"
        
        # return x_label, y_label, title
        return title if title else "График по точкам"
        
    except (EOFError, KeyboardInterrupt):
        # return "X", "Y", "График по точкам"
        return "График по точкам"

# Дополнительная функция для быстрой настройки размеров
def set_custom_font_sizes(base_size=FONT_SIZE_BASE):
    """Устанавливает кастомные размеры шрифтов на основе базового размера"""
    global FONT_SIZE_BASE, FONT_SIZE_TITLE, FONT_SIZE_AXES
    global FONT_SIZE_TICKS, FONT_SIZE_LEGEND, FONT_SIZE_ANNOTATIONS
    
    FONT_SIZE_BASE = base_size
    FONT_SIZE_TITLE = base_size + 6
    FONT_SIZE_AXES = base_size + 4
    FONT_SIZE_TICKS = base_size
    FONT_SIZE_LEGEND = base_size
    FONT_SIZE_ANNOTATIONS = base_size - 2
    
    print(f"Установлены размеры шрифтов (базовый: {base_size})")

# Функция для показа текущих настроек
def show_font_settings():
    """Показывает текущие настройки шрифтов"""
    print("\nТекущие настройки шрифтов:")
    print(f"Базовый размер: {FONT_SIZE_BASE}")
    print(f"Заголовок: {FONT_SIZE_TITLE}")
    print(f"Оси: {FONT_SIZE_AXES}")
    print(f"Метки: {FONT_SIZE_TICKS}")
    print(f"Легенда: {FONT_SIZE_LEGEND}")
    print(f"Аннотации: {FONT_SIZE_ANNOTATIONS}")
