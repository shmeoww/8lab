def factorial(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"Число должно быть целым, получен {type(n).__name__}")   
    
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    
    if n == 1 or n == 0:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result