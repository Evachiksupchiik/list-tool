# list_processor.py
#Звичайний процесор для роботи зі списками
def calculate_sum(data_list):
    """Обчислює суму всіх елементів у списку."""
    return sum(data_list)

def get_average(data_list):
    """Обчислює середнє арифметичне елементів списку."""
    if not data_list:
        return 0
    return sum(data_list) / len(data_list)

def find_max(data_list):
    """Знаходить максимальний елемент у списку."""
    return max(data_list)

# Приклад використання функцій:
numbers = [10, 20, 30, 40, 50]

print(f"Список: {numbers}")
print(f"Сума: {calculate_sum(numbers)}")
print(f"Середнє: {get_average(numbers)}")
print(f"Максимум: {find_max(numbers)}")
