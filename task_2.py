import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)-8s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',

    handlers=[
        logging.StreamHandler(), # В консоль
        logging.FileHandler('factorial.txt', encoding='utf-8')  # В файл factorial.txt
    ]
)

logger = logging.getLogger(__name__)

def factorial(n: int) -> int:
    logger.info(f"Начало: factorial({n})")
    
    if not isinstance(n, int) or isinstance(n, bool):
        logger.error(f"Неправильный тип: {type(n).__name__}")
        raise TypeError(f"Нужно целое число, а не {type(n).__name__}")
    
    if n < 0:
        logger.error(f"Отрицательное число: {n}")
        raise ValueError("Факториал только для положительных чисел")
    
    if n <= 1:
        logger.debug(f"Базовый случай: {n}! = 1")
        logger.info(f"Результат: {n}! = 1")
        return 1
    
    logger.debug(f"Вычисляем {n}!")
    
    result = 1
    for i in range(2, n + 1):
        result *= i
        logger.debug(f"Шаг {i-1}: умножили на {i}, получили {result}")
    
    logger.info(f"Успешно: {n}! = {result}")
    return result
    
print("\n1.factorial(5):")
result = factorial(5)
print(f"Результат: {result}")
    
print("\n2.factorial(0):")
result = factorial(0)
print(f"Результат: {result}")
    
print("\n3.Ошибка отрицательное число:")
try:
    factorial(-3)
except ValueError as e:
    print(f"Ошибка: {e}")
    
print("\n4.Ошибка Не число:")
try:
    factorial("abc")
except TypeError as e:
    print(f"   Ошибка: {e}")