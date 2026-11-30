import math

def cos_taylor(x: float, terms: int = 10) -> float:
    """
    Вычисляет cos(x) через разложение в ряд Маклорена.
    
    Параметры:
        x (float): угол в радианах;
        terms (int): количество членов ряда для суммирования. Чем больше, тем точнее.
        
    Возвращает:
        float: приближённое значение косинуса угла x.
    """
    result = 0.0
    for n in range(terms):
        power = 2 * n                 # степень x: 0, 2, 4, 6...
        sign = (-1) ** n              # чередование знака: +, -, +, -...
        numerator = x ** power        # x в нужной степени
        denominator = math.factorial(power)  # факториал этой же степени
        
        term = sign * numerator / denominator
        result += term
        
    return result

# Пример использования и сравнение со встроенной функцией
if __name__ == "__main__":
    angle_deg = 60                  # угол в градусах
    angle_rad = math.radians(angle_deg)  # переводим в радианы
    
    approx = cos_taylor(angle_rad, terms=8)
    exact = math.cos(angle_rad)
    error = abs(exact - approx)
    
    print(f"Угол: {angle_deg}° ({angle_rad:.4f} рад)")
    print(f"Ряд Тейлора ({8} членов): {approx:.10f}")
    print(f"math.cos():             {exact:.10f}")
    print(f"Абсолютная погрешность: {error:.2e}")