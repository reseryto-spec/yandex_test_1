# Решето Эратосфена

Поиск всех простых чисел до N с эффективностью **O(n log log n)**.

## Установка

```bash
git clone https://github.com/reseryto-spec/yandex_test_1.git
cd sieve-of-eratosthenes
python main.py

Требуется Python 3.8+ (стандартная библиотека, без зависимостей).

Использование
python
from main import find_prime_numbers

primes = find_prime_numbers(100)
print(primes)  # [2, 3, 5, 7, 11, ..., 97]
Для чисел > 10 млн используйте оптимизированную версию:

python
from main import find_prime_numbers_optimized

primes = find_prime_numbers_optimized(10_000_000)
API
find_prime_numbers(n: int) -> list[int]
Базовая версия. Возвращает список простых чисел от 2 до n.
При n < 2 возвращает пустой список.

find_prime_numbers_optimized(n: int) -> list[int]
Оптимизированная версия с bytearray. Экономия памяти ~28x.

Сложность
Время	Память
Базовая	O(n log log n)	O(n)
Оптимизированная	O(n log log n)	O(n)
log log n растёт крайне медленно — для n = 10⁹ значение ≈ 3.0.
На практике алгоритм близок к линейному.

Примеры
python
>>> find_prime_numbers(20)
[2, 3, 5, 7, 11, 13, 17, 19]

>>> find_prime_numbers(1)
[]

>>> find_prime_numbers_optimized(1_000_000)
# 78 498 простых чисел за ~0.1с
Тесты
bash
python main.py  # тесты запускаются автоматически
