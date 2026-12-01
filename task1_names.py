def sum_positive_numbers(numbers):
    total_sum = 0
    for number in numbers:
        if number > 0:
            total_sum += number
    return total_sum