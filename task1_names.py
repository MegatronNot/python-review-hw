def sum_positive(numbers):
    """Возвращает сумму всех положительных чисел в списке."""
    total = 0
    for number in numbers:
        if number > 0:
            total += number
    return total