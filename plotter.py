import matplotlib.pyplot as plt
from typing import List, Tuple, Optional
import numpy as np
from scipy import stats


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

def linear_regression(x_data: List[float], y_data: List[float]) -> Tuple[float, float, float]:
    """Вычисляет коэффициенты линейной регрессии y = kx + b и R²"""
    if len(x_data) < 2:
        return 0, 0, 0
    
    x = np.array(x_data)
    y = np.array(y_data)
    
    # Вычисляем коэффициенты прямой y = kx + b
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
    r_squared = r_value ** 2
    
    return slope, intercept, r_squared

def add_regression_line(ax, x_data: List[float], y_data: List[float], 
                       color: str = 'red', label: str = "Линейная аппроксимация", 
                       linewidth: int = 2):
    """Добавляет линию линейной регрессии на график"""
    if len(x_data) < 2:
        print("Недостаточно точек для построения аппроксимации")
        return None
    
    k, b, r_squared = linear_regression(x_data, y_data)
    
    # Создаем точки для линии регрессии
    x_min, x_max = min(x_data), max(x_data)
    x_line = np.linspace(x_min, x_max, 100)
    y_line = k * x_line + b
    
    # Рисуем линию
    ax.plot(x_line, y_line, color=color, linewidth=linewidth, label=label, linestyle='--', alpha=0.8)
    
    # Выводим уравнение и R²
    equation = f"y = {k:.4f}x + {b:.4f}"
    print(f"Уравнение аппроксимирующей прямой: {equation}")
    print(f"Коэффициент детерминации R² = {r_squared:.4f}")
    
    return equation, r_squared

def get_extrema_options() -> Tuple[bool, bool]:
    """Запрос у пользователя, какие экстремумы отображать"""
    print("\n=== НАСТРОЙКА ОТОБРАЖЕНИЯ ЭКСТРЕМУМОВ ===")
    
    while True:
        try:
            show_maxima = input("Отображать максимумы? (y/n): ").strip().lower()
            if show_maxima in ['y', 'н', 'д', 'да']:
                show_maxima = True
                break
            elif show_maxima in ['n', 'т', 'нет', 'н']:
                show_maxima = False
                break
            else:
                print("Пожалуйста, введите 'y' или 'n'")
        except (EOFError, KeyboardInterrupt):
            return True, True
    
    while True:
        try:
            show_minima = input("Отображать минимумы? (y/n): ").strip().lower()
            if show_minima in ['y', 'н', 'д', 'да']:
                show_minima = True
                break
            elif show_minima in ['n', 'т', 'нет', 'н']:
                show_minima = False
                break
            else:
                print("Пожалуйста, введите 'y' или 'n'")
        except (EOFError, KeyboardInterrupt):
            return True, True
    
    return show_maxima, show_minima

def format_extrema_coordinates(extrema: List[Tuple[float, float]], extrema_type: str, x_label: str, y_label: str) -> str:
    """Форматирует координаты экстремумов для легенды"""
    if not extrema:
        return f"{extrema_type}: не найдены"
    
    if len(extrema) <= 1000:
        # Для 3 и менее экстремумов показываем все координаты
        coords = []
        for i, (x, y) in enumerate(extrema, 1):
            coords.append(f"{extrema_type}{i}:")
            coords.append(f" {x_label} = {x:.4f}")
            coords.append(f" {y_label} = {y:.4f}")
        return "\n".join(coords)
    else:
        # Для большего количества показываем только количество
        return f"{extrema_type}: {len(extrema)} точек"

def find_unique_extrema_simple(x_data: List[float], y_data: List[float], 
                             noise_filter: int = 2) -> Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]:
    """
    Простой и эффективный поиск экстремумов по изменению направления
    noise_filter - игнорировать первые N точек после смены направления (фильтр шумов)
    """
    if len(y_data) < 5:
        return [], []
    
    minima = []
    maxima = []
    
    # Определяем начальное направление
    direction = 1 if y_data[1] > y_data[0] else -1  # 1 - рост, -1 - падение
    
    for i in range(2, len(y_data) - noise_filter):
        # Определяем текущее направление (по нескольким точкам для устойчивости)
        current_dir = 0
        if all(y_data[j] > y_data[j-1] for j in range(i, i + noise_filter)):
            current_dir = 1
        elif all(y_data[j] < y_data[j-1] for j in range(i, i + noise_filter)):
            current_dir = -1
        
        if current_dir != 0 and current_dir != direction:
            # Нашли смену направления - экстремум
            extremum_idx = i - 1  # точка перед сменой направления
            
            if direction == 1:  # был рост -> началось падение = максимум
                maxima.append((x_data[extremum_idx], y_data[extremum_idx]))
            else:  # было падение -> начался рост = минимум
                minima.append((x_data[extremum_idx], y_data[extremum_idx]))
            
            direction = current_dir  # обновляем направление
    
    print(f"Найдено минимумов: {len(minima)}, максимумов: {len(maxima)}")
    return minima, maxima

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
    
    x_label = f"${x_label}$" if not x_label.startswith('$') or not x_label.endswith('$') else x_label
    y_label = f"${y_label}$" if not y_label.startswith('$') or not y_label.endswith('$') else y_label
    title = f"{title}" if not title.startswith('') or not title.endswith('') else title

    if not x_data or not y_data:
        print("Нет данных для построения графика!")
        return
    
    show_maxima, show_minima = get_extrema_options()

    # Спрашиваем пользователя, нужно ли строить аппроксимацию
    try:
        show_regression = input("\nПостроить аппроксимирующую прямую? (y/n): ").strip().lower()
        show_regression = show_regression in ['y', 'н', 'д', 'да']
    except:
        show_regression = False

    # Проверяем, есть ли погрешности для отображения
    has_errors = (x_errors is not None and any(err != 0 for err in x_errors)) or \
                 (y_errors is not None and any(err != 0 for err in y_errors))
    try:
        # Устанавливаем стиль с увеличенными шрифтами
        set_plot_style()
        
        # Создаем figure с увеличенным размером
        fig = plt.figure(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))

        ax = fig.add_subplot(111)
        
        minima, maxima = find_unique_extrema_simple(x_data, y_data, noise_filter=3)

        print(f"Найдено минимумов: {len(minima)}, максимумов: {len(maxima)}")

        # Выводим координаты экстремумов
        if minima:
            print("Минимумы:")
            for i, (x, y) in enumerate(minima, 1):
                print(f"  min{i}: x={x:.4f}, y={y:.4f}")
        if maxima:
            print("Максимумы:")
            for i, (x, y) in enumerate(maxima, 1):
                print(f"  max{i}: x={x:.4f}, y={y:.4f}") 

        legend_handles = []
        legend_labels = []

        legend_handles_mi = []
        legend_labels_mi = []
        legend_handles_ma = []
        legend_labels_ma = []

        if has_errors:
            # С погрешностями
            if show_regression:
                # Только точки без соединяющей линии
                line = ax.errorbar(x_data, y_data,
                            xerr = x_errors,
                            yerr=y_errors,
                            fmt='bo', linewidth = 0, markersize = 8, alpha = 0.8,  # linewidth=0 убирает линию
                            capsize = 4, capthick = 1, elinewidth = 1,
                            label = f"Данные ({len(x_data)} точек)")
            else:
                # Точки с соединяющей линией
                line = ax.errorbar(x_data, y_data,
                            xerr = x_errors,
                            yerr=y_errors,
                            fmt='bo-', linewidth = 2, markersize = 8, alpha = 0.8,
                            capsize = 4, capthick = 1, elinewidth = 1,
                            label = f"Данные ({len(x_data)} точек)")

            legend_handles.append(line)
            # legend_labels.append(f"Данные ({len(x_data)} точек)")
            print("Построен график с погрешностями измерений")
        else:
            # Без погрешностей 
            # Построение графика
            # Адаптируем размер маркеров и толщину линии  в зависимости от количества точек
            num_points = len(x_data)
            if num_points <= 10:
                marker_size = 8
                line_width = 2
            elif num_points <= 50:
                marker_size = 6
                line_width = 1.5
            else:
                marker_size = 4
                line_width = 1

            # Если строим аппроксимацию, показываем только точки
            if show_regression:
                # Только точки без соединяющей линии
                line, = ax.plot(x_data, y_data, 'bo', markersize=marker_size, 
                           alpha=0.8, label=f"Данные ({len(x_data)} точек)")
            else:
                # Точки с соединяющей линией
                line, = ax.plot(x_data, y_data, 'bo-', linewidth=line_width, markersize=marker_size, 
                           alpha=0.8, label=f"Данные ({len(x_data)} точек)")
        
        legend_handles.append(line)
        # legend_labels.append(f"Данные ({len(x_data)} точек)")

        # Отмечаем ВСЕ минимумы
        if minima and show_minima:
            if minima:
                min_x, min_y = zip(*minima)
                min_scatter = ax.scatter(min_x, min_y, color='red', s=100, zorder=5, 
                                       marker='v', edgecolors='darkred', linewidth=2,
                                       label=f'Минимумы ({len(minima)})')
                legend_handles_mi.append(min_scatter)
                legend_labels_mi.append("Минимумы")

            # for i, (x, y) in enumerate(minima, 1):
            # Создаем невидимый handle для текста координат
                from matplotlib.patches import Rectangle
                invisible_patch = Rectangle((0, 0), 1, 1, fill=False, edgecolor='none', visible=False)
                legend_handles_mi.append(invisible_patch)
                legend_labels_mi.append(format_extrema_coordinates(minima, "Min ", x_label, y_label))
            
            # Подписи для минимумов
                for i, (x, y) in enumerate(minima, 1):
                    ax.annotate(f'min{i}', (x, y), xytext=(5, 10), 
                              textcoords='offset points', fontsize=FONT_SIZE_ANNOTATIONS-2,
                              bbox=dict(boxstyle='round,pad=0.2', facecolor='red', alpha=0.8),
                              ha='center')        


        
        # Отмечаем ВСЕ максимумы
        if maxima and show_maxima:
            if maxima:
                max_x, max_y = zip(*maxima)
                max_scatter = ax.scatter(max_x, max_y, color='green', s=100, zorder=5,
                                       marker='^', edgecolors='darkgreen', linewidth=2,
                                       label=f'Максимумы ({len(maxima)})')
                legend_handles_ma.append(max_scatter)
                legend_labels_ma.append("Максимумы")

            # for i, (x, y) in enumerate(maxima, 1):
            # Создаем невидимый handle для текста координат
                from matplotlib.patches import Rectangle
                invisible_patch = Rectangle((0, 0), 1, 1, fill=False, edgecolor='none', visible=False)
                legend_handles_ma.append(invisible_patch)
                legend_labels_ma.append(format_extrema_coordinates(maxima, "Max ", x_label, y_label))
            
            # Подписи для максимумов
                for i, (x, y) in enumerate(maxima, 1):
                    ax.annotate(f'max{i}', (x, y), xytext=(5, -15), 
                              textcoords='offset points', fontsize=FONT_SIZE_ANNOTATIONS-2,
                              bbox=dict(boxstyle='round,pad=0.2', facecolor='green', alpha=0.8),
                              ha='center')

        # Умная настройка осей (упрощенная версия)
        x_min, x_max = min(x_data), max(x_data)
        y_min, y_max = min(y_data), max(y_data)
        
        # Определяем, есть ли и положительные и отрицательные значения по Y
        has_positive_y = any(y > 0 for y in y_data)
        has_negative_y = any(y < 0 for y in y_data)
        has_both_signs_y = has_positive_y and has_negative_y
        
        # Настройка осей
        
        
        if has_both_signs_y:
            # Если есть оба знака - ось X проходит через 0
            ax.spines['bottom'].set_position('zero')
            ax.spines['right'].set_visible(False)
            ax.spines['top'].set_visible(False)

            # Гарантируем, что 0 по оси X всегда в пределах видимости
            x_min, x_max = ax.get_xlim()
            y_min, y_max = ax.get_ylim()

            # Если 0 не виден по оси X, расширяем диапазон чтобы включить его
            if y_min > 0:
                ax.set_ylim(0, y_max * 1.05)  # Добавляем немного места справа
            elif y_max < 0:
                ax.set_ylim(y_min * 1.05, 0)  # Добавляем немного места слева
            else:
                # 0 уже в диапазоне, оставляем как есть
                pass
            
            # Автоматически подбираем масштаб для оси Y чтобы данные хорошо смотрелись
            ax.set_xlim(x_min, x_max)
        else:
            # Если только один знак - оставляем классическое расположение
            # ax.spines['bottom'].set_position('zero')  # Или оставляем через 0 для единообразия
            # ax.spines['left'].set_position('zero')
            # ax.spines['right'].set_visible(False)
            # ax.spines['top'].set_visible(False)
            pass
        
        # Добавляем отступы
        x_padding = (x_max - x_min) * 0.05
        y_padding = (y_max - y_min) * 0.05
        ax.set_xlim(x_min - x_padding, x_max + x_padding)
        ax.set_ylim(y_min - y_padding, y_max + y_padding)

        if has_both_signs_y:
            # Если есть оба знака, расширяем диапазон по Y симметрично
            y_abs_max = max(abs(y_min), abs(y_max))
            ax.set_ylim(-y_abs_max * 1.1, y_abs_max * 1.1)
        else:
            # Если один знак - обычные отступы
            ax.set_ylim(y_min - y_padding, y_max + y_padding)

        # Настройки осей с увеличенными шрифтами
        ax.set_xlabel(x_label, fontsize=FONT_SIZE_AXES, 
                  fontweight=FONT_WEIGHT_AXES, labelpad=10,
                      horizontalalignment='right',
                      x=0.95)
        ax.set_ylabel(y_label, fontsize=FONT_SIZE_AXES, 
                  fontweight=FONT_WEIGHT_AXES, labelpad=5)
        ax.set_title(title, fontsize=FONT_SIZE_TITLE, 
                 fontweight=FONT_WEIGHT_TITLE, pad=15)
        
        # Сетка и легенда
        ax.grid(True, alpha=0.3, linestyle='--', linewidth=1)



        # Добавляем линейную регрессию если нужно
        regression_info = None
        if show_regression and len(x_data) >= 2:
            regression_info = add_regression_line(ax, x_data, y_data, color='orange', 
                                              label="Линейная аппроксимация")
            
            '''if regression_info:
                equation, r_squared = regression_info
                # Добавляем уравнение в легенду
                from matplotlib.patches import Rectangle
                invisible_patch = Rectangle((0, 0), 1, 1, fill=False, edgecolor='none', visible=False)
                legend_handles.append(invisible_patch)
                legend_labels.append(f"Аппроксимация: {equation}")
                
                invisible_patch2 = Rectangle((0, 0), 1, 1, fill=False, edgecolor='none', visible=False)
                legend_handles.append(invisible_patch2)
                legend_labels.append(f"R² = {r_squared:.4f}")'''


        if legend_handles:
            main_legend = ax.legend(legend_handles, legend_labels, loc='upper left', framealpha=0.9)
            ax.add_artist(main_legend)
        
        # Объединяем колонки
        all_handles = legend_handles_mi + legend_handles_ma
        all_labels = legend_labels_mi + legend_labels_ma
    
        # Создаем легенду с двумя колонками
        if all_handles:
            legend = ax.legend(all_handles, all_labels, 
                         loc='best', framealpha=0.9,
                         ncol=2,
                         columnspacing=1.5,
                         handlelength=0.8,
                         handletextpad=0.5)
        

        # Минимизируем отступы вокруг графика
        plt.tight_layout(pad=0.1)

        
        print("График построен успешно! Закройте окно для продолжения.")
        plt.show()
        
    except Exception as e:
        print(f"Ошибка при построении графика: {e}")
        import traceback
        traceback.print_exc()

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
