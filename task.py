# 1
def greet(name=None):
    if name is None or name == "":
        return "Привет, Гость!"
    else:
        return f"Привет, {name}!"

# 2
def is_even(number):
    return number % 2 == 0

# 3
def find_max(a, b, c):
    max_num = a
    if b > max_num:
        max_num = b
    if c > max_num:
        max_num = c
    return max_num

# 4
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b != 0:
            return a / b
        else:
            return "Ошибка: деление на ноль"
    else:
        return "Неизвестная операция"

# 5
def count_chars(text):
    char_count = {}
    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

# 6
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

# 7
def factorial(n):
    if n < 0:
        return "Факториал отрицательного числа не определен"
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

