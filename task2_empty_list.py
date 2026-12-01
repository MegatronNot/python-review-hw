def get_max(nums):
    """Возвращает максимальный элемент списка или None, если список пуст."""
    if not nums:
        return None
    maximum = nums[0]
    for n in nums:
        if n > maximum:
            maximum = n
    return maximum