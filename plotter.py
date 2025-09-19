import matplotlib.pyplot as plt
from typing import List

def plot_graph(x_data: List[float], y_data: List[float], 
              x_label: str = "X", y_label: str = "Y", 
              title: str = "График по точкам") -> None:
    """Построение графика с настройками"""
    
    if not x_data or not y_data:
        print("Нет данных для построения графика!")
        return
    
    try:
        plt.rcParams.update({
            'font.size': 16,
            'axes.titlesize': 20,
            'axes.labelsize': 18,
            'xtick.labelsize': 14,
            'ytick.labelsize': 14,
            'legend.fontsize': 14,
            'figure.titlesize': 22
        })
        plt.figure(figsize=(14, 9))
        
        # Построение графика
        plt.plot(x_data, y_data, 'bo-', linewidth=2, markersize=8, 
                alpha=0.7, label=f'Точек: {len(x_data)}')
        
        # Подписи точек (только если точек не слишком много)
        if len(x_data) <= 20:
            for i, (x, y) in enumerate(zip(x_data, y_data)):
                plt.annotate(f'({x:.2f}, {y:.2f})', (x, y), 
                           textcoords="offset points", 
                           xytext=(0,10), ha='center', 
                           fontsize=12, alpha=0.9)
        
        # Настройки осей
        plt.xlabel(x_label, fontsize=20)
        plt.ylabel(y_label, fontsize=20)
        plt.title(title, fontsize=14)
        
        # Сетка и легенда
        plt.grid(True, alpha=0.3)
        plt.legend()
        
        # Автоматическое масштабирование
        plt.tight_layout()
        
        print("График построен успешно! Закройте окно для продолжения.")
        plt.show()
        
    except Exception as e:
        print(f"Ошибка при построении графика: {e}")

def get_graph_labels() -> tuple:
    """Получение меток для графика от пользователя"""
    try:
        x_label = input("Введите название оси X: ").strip() or "X"
        y_label = input("Введите название оси Y: ").strip() or "Y"
        title = input("Введите заголовок графика: ").strip() or "График по точкам"
        
        return x_label, y_label, title
        
    except (EOFError, KeyboardInterrupt):
        return "X", "Y", "График по точкам"
