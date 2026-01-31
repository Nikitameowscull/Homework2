# Task 1

a = int(input("Введіть ваше число: "))
b = a * a
print(f"Ваше число у квадраті буде {b}")


# Task 2

def say_hello():
    print("Привіт світ!")


say_hello()

# Task 3
n = int(input("Перше число"))
m = int(input("Друге число"))


def add_numbers(n, m):
    b = n + m


print(b)


# Task 4

def Numbers(a):
    s = 0
    for i in a:
        s += i
    print(s / len(a))


a = int(input())

Numbers(a)


# Task 5

def power_function(x, n=2):
    return x ** n


# Task 6

def calculate_rectangle_area(width, height):
    if width < 0 or height < 0:
        return "Помилка: Розміри не можуть бути від'ємними"

    return width * height


area = calculate_rectangle_area(5, 10)
print(f"Площа прямокутника: {area}")