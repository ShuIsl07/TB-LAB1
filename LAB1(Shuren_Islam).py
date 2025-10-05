def calculate_iin_checksum(iin):
    """
    Вычисление контрольного числа ИИН по алгоритму Модуль 11
    """
    # Преобразуем ИИН в список цифр
    digits = [int(d) for d in str(iin)]
    
    # Проход 1: веса от 1 до 11
    weights1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    S1 = sum(digits[i] * weights1[i] for i in range(len(digits)))
    C1 = S1 // 11
    K1 = S1 - C1 * 11
    
    # Если контрольное число меньше 10, возвращаем его
    if K1 < 10:
        return K1
    
    # Проход 2: веса от 3 до 11, затем 1, 2
    weights2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
    S2 = sum(digits[i] * weights2[i] for i in range(len(digits)))
    C2 = S2 // 11
    K2 = S2 - C2 * 11
    
    return K2

# Тестирование функции
def test_iin_calculation():
    print("=== Лабораторная работа №1: Расчет контрольного числа ИИН ===\n")
    
    # Пример из задания
    test_iin = "02010351234"  # 11 цифр без контрольного разряда
    checksum = calculate_iin_checksum(test_iin)
    
    print(f"ИИН без контрольного разряда: {test_iin}")
    print(f"Контрольное число: {checksum}")
    print(f"Полный ИИН: {test_iin}{checksum}")
    
    # Пример для проверки второго прохода
    test_iin2 = "85080831073"
    checksum2 = calculate_iin_checksum(test_iin2)
    
    print(f"\nПример для второго прохода:")
    print(f"ИИН без контрольного разряда: {test_iin2}")
    print(f"Контрольное число: {checksum2}")
    print(f"Полный ИИН: {test_iin2}{checksum2}")

# Запуск тестов
test_iin_calculation()
