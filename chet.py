def check_parity(numbers_str):
    # Разделяем строку на список чисел
    try:
        numbers = [float(num.strip()) for num in numbers_str.split(',')]
    except ValueError:
        return "Ошибка: Введите числа, разделенные запятыми"
    
    results = []
    for num in numbers:
        # Проверяем, является ли число целым
        if num.is_integer():
            if int(num) % 2 == 0:
                results.append(f"{int(num)} - четное")
            else:
                results.append(f"{int(num)} - нечетное")
        else:
            results.append(f"{num} - не целое число")
    
    return "\n".join(results)

# Пример использования
def main():
    numbers_input = input("Введите числа через запятую: ")
    print(check_parity(numbers_input))

if __name__ == "__main__":
    main()