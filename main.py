# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

"""
Модуль для нахождения всех простых чисел до заданного числа N
с использованием алгоритма "Решето Эратосфена".

Алгоритмическая сложность:
- Временная: O(n log log n)
- Пространственная: O(n)

Автор: [Ваше имя]
Дата: [Текущая дата]
"""


def find_prime_numbers(n: int) -> list[int]:
    """
    Находит все простые числа в диапазоне от 2 до n включительно.

    Реализует классический алгоритм "Решето Эратосфена" с оптимизациями:
    - Проверка делителей только до sqrt(n)
    - Вычёркивание кратных начиная с i^2

    Args:
        n (int): Верхняя граница диапазона поиска (включительно)

    Returns:
        list[int]: Список простых чисел от 2 до n

    Raises:
        TypeError: Если n не является целым числом
        ValueError: Если n отрицательное (возвращается пустой список)

    Examples:
        >>> find_prime_numbers(10)
        [2, 3, 5, 7]
        >>> find_prime_numbers(20)
        [2, 3, 5, 7, 11, 13, 17, 19]
        >>> find_prime_numbers(1)
        []
    """
    # Обработка краевых случаев
    if not isinstance(n, int):
        raise TypeError(f"Ожидалось целое число, получено {type(n).__name__}")

    if n < 2:
        return []

    # Шаг 1: Инициализация массива флагов
    # True - число потенциально простое, False - составное
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    # Шаг 2: Основной цикл алгоритма
    # Оптимизация: проверяем только до sqrt(n)
    i = 2
    while i * i <= n:
        if is_prime[i]:
            # Шаг 3: Вычёркиваем все числа, кратные i
            # Оптимизация: начинаем с i*i, так как меньшие кратные уже вычеркнуты
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
        i += 1

    # Шаг 4: Формирование результирующего списка
    primes = []
    for i in range(2, n + 1):
        if is_prime[i]:
            primes.append(i)

    return primes


def find_prime_numbers_optimized(n: int) -> list[int]:
    """
    Оптимизированная версия с улучшенным использованием памяти.
    Использует bytearray вместо списка bool для экономии памяти.

    Args:
        n (int): Верхняя граница диапазона поиска (включительно)

    Returns:
        list[int]: Список простых чисел от 2 до n
    """
    if n < 2:
        return []

    # Используем bytearray для экономии памяти (1 байт на число вместо 28 байт)
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'

    # Основной цикл с теми же оптимизациями
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            # Эффективное присваивание среза для вычеркивания
            sieve[i * i:n + 1:i] = b'\x00' * len(range(i * i, n + 1, i))

    return [i for i in range(2, n + 1) if sieve[i]]


def test_prime_functions():
    """
    Модульные тесты для проверки корректности работы функций.
    """
    test_cases = [
        (0, []),
        (1, []),
        (2, [2]),
        (3, [2, 3]),
        (10, [2, 3, 5, 7]),
        (20, [2, 3, 5, 7, 11, 13, 17, 19]),
        (30, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
        (50, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]),
    ]

    print("Запуск тестов...")
    print("=" * 50)

    for n, expected in test_cases:
        # Тестируем базовую версию
        result_basic = find_prime_numbers(n)
        assert result_basic == expected, f"Базовая версия: Ошибка для n={n}"

        # Тестируем оптимизированную версию
        result_optimized = find_prime_numbers_optimized(n)
        assert result_optimized == expected, f"Оптимизированная версия: Ошибка для n={n}"

        print(f"✓ n={n:3d}: {result_basic}")

    # Дополнительные проверки
    # Проверка на больших числах
    result = find_prime_numbers(100)
    assert len(result) == 25, f"Количество простых до 100 должно быть 25, получено {len(result)}"

    # Проверка что все числа действительно простые
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    for prime in result:
        assert is_prime(prime), f"{prime} не является простым числом!"

    print("=" * 50)
    print("Все тесты пройдены успешно! ✓")

    # Проверка типов
    try:
        find_prime_numbers("10")
        assert False, "Должно быть вызвано исключение TypeError"
    except TypeError:
        print("✓ Обработка неверного типа данных работает корректно")


def benchmark():
    """
    Сравнение производительности базовой и оптимизированной версий.
    """
    import time

    test_sizes = [10_000, 100_000, 1_000_000]

    print("\n" + "=" * 70)
    print("Сравнение производительности")
    print("=" * 70)
    print(f"{'n':<15} {'Базовая версия':<20} {'Оптимизированная':<20} {'Ускорение':<15}")
    print("-" * 70)

    for n in test_sizes:
        # Базовая версия
        start = time.perf_counter()
        result1 = find_prime_numbers(n)
        time1 = time.perf_counter() - start

        # Оптимизированная версия
        start = time.perf_counter()
        result2 = find_prime_numbers_optimized(n)
        time2 = time.perf_counter() - start

        # Проверяем, что результаты совпадают
        assert result1 == result2

        speedup = time1 / time2 if time2 > 0 else float('inf')
        print(f"{n:<15,} {time1:<20.6f} {time2:<20.6f} {speedup:<15.2f}x")

    print("-" * 70)


def main():
    """
    Главная функция с пользовательским интерфейсом.
    """
    print("=" * 50)
    print("ПОИСК ПРОСТЫХ ЧИСЕЛ МЕТОДОМ РЕШЕТА ЭРАТОСФЕНА")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nВведите верхнюю границу N (или 'q' для выхода): ").strip()

            if user_input.lower() == 'q':
                print("Программа завершена.")
                break

            n = int(user_input)

            if n < 0:
                print("Ошибка: N должно быть неотрицательным числом.")
                continue

            # Выбор метода в зависимости от размера
            if n > 10_000_000:
                print("Для больших чисел используется оптимизированная версия...")
                primes = find_prime_numbers_optimized(n)
            else:
                primes = find_prime_numbers(n)

            # Вывод результатов
            print(f"\nНайдено простых чисел: {len(primes)}")

            # Показываем первые и последние числа, если их много
            if len(primes) <= 20:
                print(f"Простые числа до {n}: {primes}")
            else:
                print(f"Первые 10 чисел: {primes[:10]}")
                print(f"Последние 10 чисел: {primes[-10:]}")

            # Дополнительная статистика
            if n >= 100:
                last_interval_start = max(2, n - n // 10)
                last_primes = [p for p in primes if p >= last_interval_start]
                density = len(last_primes) / (n - last_interval_start + 1) * 100
                print(f"\nСтатистика:")
                print(f"  Плотность простых чисел в последних 10% диапазона: {density:.2f}%")
                print(f"  Наибольшее простое число ≤ {n}: {primes[-1]}")

        except ValueError:
            print("Ошибка: Введите целое число.")
        except MemoryError:
            print("Ошибка: Недостаточно памяти для обработки такого большого числа.")
            print("Попробуйте число поменьше или используйте оптимизированную версию.")
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    # Запуск тестов перед основной программой
    test_prime_functions()

    # Опционально: запуск бенчмарка
    benchmark()

    # Основная программа
    main()