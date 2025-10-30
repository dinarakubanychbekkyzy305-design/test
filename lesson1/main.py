# name="dinara"       str
# age=20              int
# height=1.65         float
# is_student = False  bool

# name="dinara"       
# age=20              
# height=1.65         
# is_student = False  

# print(age)
# input("gduhguyd")

# print(10>2)


#password=input("введите пароль")


#print(password)

# if age<12:
#     stage ="baby"
# elif age<18:
#     stage="teen"
# else :
#     stage="adult"

# print(f"hello {name}, you {stage}")


# is_active = True
# is_logged_in = False

# print( 5 > 3)
# print( 10 == 2)


# x = 5
# print(type(x))

# y = 3.14
# print(type(y))

# name = "ali"
# print(type(name))

# flag = True
# print(type(flag))

# name = "Динара"
# age = 18

# print("привет")
# print(5 + 18)
# print("Меня зовут" , name)
# print(f"Мне {age} лет")


# name = input("Введите ваше имя :")
# print(f"Привет, {name}!")

# age = int(input("Введите ваш возраст :"))
# height = float(input("Введите ваш рост :"))
# print(f"{age}  {height}")




# + 

# -

# *

# /

# //

# %

# **


# ==

# !=

# >

# <

# >=

# <=


# and
# or 
# not



# if 
# elif 
# else
    

# if условие1:
#     # выполняется если условие true
# elif условие2:
#     # выполняется если условие false
# else:
#     #выполняется если все условие false


# age = int(input("Введите ваш возраст :"))

# if age < 12:
#     print("Ты ребенок")
# elif age < 18:
#     print("Ты подросток")
# else:
#     print("Ты взрослый")


# a = int(input("Введите число а :"))
# b = int(input("Введите число b :"))

# if a > 0 and b > 0:
#     print("Оба числа положительные")
# elif a > 0 or b > 0:
#     print("Хотя бы одно число положительное")
# else:
#     print("Оба числа неположительные")


# password = input("Введите пароль :")

# if password == "12345": 
#     print("Доступ разрешен")
# else: 
#     print("Доступ запрешен")



# name = input("Как тебя зовут?")
# age = int(input("Сколько тебе лет?"))
# language = input("Какой твой любимый язык программирования")

# if age < 12:
#     stage = "Ребенок"
# elif age < 18:
#     stage = "Подросток"
# else:
#     stage = "Взрослый"

# print(f"Привет, {name}! Ты {stage}.")
# print(f"Твой любимый язык: {language}")


# number = int(input("Введите число : "))

# if number > 0:
#     print("Положительное число")
# elif number < 0:
#     print("Отрицательное число")
# else:
#     print("ноль")


# password = "12345"

# user_input = input("Введите пароль : ")

# if user_input == password:
#     print("Доступ разрешен")
# else:
#     print("Доступ запрещен")




# grade1 = int(input("Введите первую оценку"))

# grade2 = int(input("Введите вторую оценку"))

# grade3 = int(input("Введите третью оценку"))

# average = (grade1 + grade2 + grade3) /3
# print(f"Средний балл: {average}")

# if average >= 90:
#     print("Отлично")
# elif average >= 75:
#     print("хорошо")
# elif average >=60:
#     print("удовлетворительно")
# else:
#     print("попробуй еще раз")




# print ("=== простой калькулятор ===")
# a = float(input("Введите первое число:"))
# b = float(input("Введите второе число:"))
# operation = input("Введите операцию (+ , - , *, /,:)")

# if operation == "+":
#     print


# print("=== Простой калькулятор ===")

# a = float(input("Введите первое число: "))
# b = float(input("Введите второе число: "))
# operation = input("Введите операцию (+, -, *, /,): ")


# if operation == '+':
#     print("Результат:", a + b)
# elif operation == '-':
#     print("Результат:", a - b)
# elif operation == '*':
#     print("Результат:", a * b)
# elif operation == '/':
#     print("Результат:", a / b)
#     if b != 0:
#         print("Результат:", a / b)
#     else:
#         print("Ошибка: деление на ноль!")
# else:
#     print("Ошибка: неизвестная операция")




# for i in range(10):
#     print("Привет")


# for переменая in последвательность:
#     # тело цикла

# for i in range(5):
#     print("Цикл", i)

# for i in range(1, 11):
#     print(i)


# word = "Python"
# for letter in word:
#     print(letter)


# while условие:
#     # тело цикла

# i = 1
# while i <= 9:
#     print("счет", i)
#     i += 1




# while True:
#     print("я буду выполняться вечно")


# password = ""
# while password != "python":
#     password = input("Введите пароль : ")
# print("Доступ разрешен")


# for san in range(10):
#     if san == 5:
#         break
#     print(san)

# for i in range(6):
#     if i == 3:
#         continue
#     print(i)


# total = 0
# for i in range(1, 101):
#     total += i
# print("Сумма чисел от 1 до 100", total)

# for i in range(1, 10):
#     if i % 2 == 0:
#         print("Первое четное", i)
        

# for i in range(1, 10):
#     if i % 2 == 0:
#         continue
#     print(i)

# print("=== программа Угадай число ===")
         
# secret = 7
# guess = 0

# while guess != secret:
#     guess = int(input("Введите число от 1 до 10 : "))
#     if guess < secret:
#         print("Мало")
#     elif guess > secret:
#         print("Много")
#     else:
#         print("Верно")







# for i in range(2, 10):          
#     for j in range(1, 11):      
#         print(f"{i} × {j} = {i * j}")
#     print()



#дз

# N=int(input("введите число N:"))
# for i in range(1, N+1):
#     print(i)



# N = int(input("Введите число N: "))
# result = N * (N + 1) // 2
# print(f"Сумма чисел от 1 до {N} равна {result}")



# N = int(input("Введите число N: "))
# print("Четные числа от 1 до", N, ":")
# for i in range(1, N + 1):
#     if i % 2 == 0:
#         print(i)



# sum = 0
# number = 1
# while number != 0:
#     number = int(input("Введите число: "))
#     sum += number
# print("Сумма всех введенных чисел (кроме 0):", sum)


# x = int(input("Введите число x: "))
# print(f"Таблица умножения для числа {x}:")
# for i in range(1, 11):
#     result = x * i
#     print(f"{x} x {i} = {result}")


# n= int(input("Введите число: "))
# total = 0
# while n > 0:
#     digit = n % 10
#     total += digit
#     n //= 10
# print("Сумма цифр числа =", total)


# for i in range(1, 21):
#     if i == 5 or i == 10:
#         continue
#     print(i)


# s = input("Введите строку: ").lower()
# vowels = "аеёиоуыэюя"
# count = 0

# for ch in s:
#     if ch in vowels:
#         count += 1

# print("Количество гласных букв:", count)



# for i in range (1,100):
#     if i %2==0:
#         continuen
#         print(i)

# n = int(input("Введите число n: "))

# if n <= 0:
#     print("Пожалуйста, введите положительное число.")
# elif n == 1:
#     print("0")
# else:
#     a, b = 0, 1
#     print(a)
#     print(b)
#     for _ in range(2, n):
#         next_fib = a + b
#         print(next_fib)
#         a = b
#         b = next_fib


# secret = 10
# guess = 0

# while guess !=secret:
#     guess =int(input("Введите число от 1 до 10:"))
#     if guess < secret:
#         print("Больше")
#     elif guess > secret:
#         print("Мало")
#     else:
#         print("Верно")








# s = input("Введите строку: ")

# for i in range(len(s)):
#     print(f"Индекс {i}: {s[i]}")


# n = int(input("Введите число: "))
# fact = 1

# for i in range(1, n + 1):
#     fact *= i
# print(f"Факториал числа {n} = {fact}")



# n = int(input("Введите число: "))
# total = 0

# while n > 0:
#     digit = n % 10
#     total += digit
#     n //= 10

# print("Сумма цифр числа =", total)


# for i in range(0, 20 ,3):
#     print(i)




# word = "python"
# for letter in word:
#     print(letter)

# while условие:
#     # тело цикла


# i = 1

# while i < 10:
#     print(i)
#     i += 1

# while True:
#     print(1)

# for i in range(10):
#     if i == 5:
#         continue
#     print(i)


# text = "Он сказал : \"Привет\""
# print(text)


# word = "python"

# print(word[::2])


# print()
# input()
# len()
# .upper() все буквы в верхний регистр
# .lower() все буквы в нижный регистр
# .title() каждое слово с заглавной
# .strip() удаляет пробелы по краям
# .replace(a , b) заменяеи a на b
# .split() разбивает строку в список
# .join() собирает строку  из списка

# text = "привет мир"
# print(text.split(","))

# name = "Алина"
# age = 18
# print("Меня зовут" + name + ". мне " + str(age) + "лет")
# print(f"меня зовут {name}. мне {age} лет")
# text = "pythonkljbdfhbodsjciohdsuighdsoicvjuidsHTIODFJIOVHDFSUIGJPODFHBIUDFGOPJDFH9UVBHSDFOIJG"
# print(len(text))



# #                       Изменяемый          Упорядоченный
    
# list   список     []          да                  да
# tuple  кортеж     ()          нет                 да
# set    множество  {}          да                  нет
# dict   словарь    {}          да                  да(ключи уникальны)



# fruits = ["apple", "banana", "orange"]
# print(fruits[0])
# print(len(fruits))

# fruits.append("mango")
# fruits.remove("banana")
# fruits.sort()
# print(fruits)


# data = (10, 20, 30)
# print(data[1])

# nums = {1,2,3,3,2,1}
# print(nums)


# user = {
#     "name": "Anima",
#     "age": 18,
#     "city": "Bishkek"
# }

# print(user["name"])
# user["age"] = 19
# user["job"] = "dev"
# print(user)


# cities=["Bishkek","osh","karakol"]
# cities.append("Naryn")
# cities.remove("osh")
# print(cities)
# print(len(cities))


# numbers=(10,20,30,40)
# print(numbers[-1])


# num={1,2,2,3,4,4,5}
# print(num)

# user={
#        "name": "Ali",
#        "age" : 17

# }
# user["country"]="Kyrgyztan"
# user["age"]=18
# print(user)




                                              # 24.10.2025
# file = open("data.txt", "r")

# "r" чтение
# "w" запись
# "a" добавление
# "x" создает новый файл

# f = open("data.txt", "r")
# text = f.read()
# print(text)
# f.close()

# with open("data.txt", "r") as f:
#     text = f.read()
#     print(text)

# with open("data.txt", "w") as f:
#     f.write("hello world")

# with open ("data.txt", "a") as f:
#     f.write("\n new page")

# with open("data.txt", "r") as f:
#     for line in f:
#         print(line.strip())


# try:
#     x = 10 / 0
# except:
#     print("Ощибка! на ноль делить нельзя")


# try:
#     num = int(input("Введите число:"))
# except ValueError:
#     print("Ощибка: введите именно Число")

# try:
#     f = open("file.txt")
#     print(f.read())
# except FileNotFoundError:
#     print("Файл не найден")
# finally:
#     print(" Программа завершена")



                                      # задача
# while True:
#     try:
#         name = input("Введите имя: ")
#         age = int(input("Введите возраст: "))
#     except ValueError:
#         print("Ошибка: Возраст должен быть числом.Попробуй еще раз.")

# with open("users.txt", "w") as f:
#     f.write("name")

                                                   # дз
# products = {
#     1: {"name": "Хлеб", "price": 25},
#     2: {"name": "Молоко", "price": 60},
#     3: {"name": "Сыр", "price": 150},
#     4: {"name": "Шоколад", "price": 90},
#     5: {"name": "Яблоки (1 кг)", "price": 80},
#     6: {"name": "Масло сливочное", "price": 120},
#     7: {"name": "Кофе", "price": 200}
#   }

# cart = []

# while True:
#     print("\n--- Меню магазина ---")
#     print("1 — Показать товары")
#     print("2 — Добавить товар в корзину")
#     print("3 — Показать корзину")
#     print("4 — Удалить товар из корзины")
#     print("5 — Сформировать чек и выйти")
#     print("0 — Выход без покупки")

#     choice = input("Выберите действие: ")

#     if choice == "1":
#         print("\nДоступные товары:")
#         for key, value in products.items():
#             print(f"{key}. {value[0]} — {value[1]} сом")

    
# elif choice == "2":
#         product_id = input("Введите номер товара: ")
#         if product_id in products:
#             cart.append(products[product_id])
#             print(f"Товар '{products[product_id][0]}' добавлен в корзину.")
#         else:
#             print("Ошибка: товара с таким номером нет.")

# elif choice == "3":
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("--- Ваша корзина ---")
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             print(f"ИТОГО: {total} сом")


# products = {
#     "1": ("Ноутбук", 45000),
#     "2": ("Смартфон", 30000),
#     "3": ("Наушники", 5000),
#     "4": ("Монитор", 20000),
#     "5": ("Клавиатура", 3500),
#     "6": ("Мышка", 2500),
#     "7": ("Флешка 64GB", 1500),
# }

# cart = []

# # elif choice == "3":
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("--- Ваша корзина ---")
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             # print(f"ИТОГО: {total} сом")

#     elif choice == "2":
#         product_id = input("Введите номер товара для добавления в корзину: ")
#         if product_id in products:
#             cart.append(products[product_id])
#             print(f"Товар '{products[product_id][0]}' добавлен в корзину.")
#         else:
#             print("Ошибка: товара с таким номером нет.")

#     elif choice == "3":
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("\n--- Ваша корзина ---")
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             print(f"ИТОГО: {total} сом")

#     elif choice == "4":
#         if not cart:
#             print("Корзина пуста. Нечего удалять.")
#         else:
#             print("\n--- Ваша корзина ---")
#             for i, item in enumerate(cart):
#                 print(f"{i + 1}. {item[0]} — {item[1]} сом")

#             try:
#                 item_to_remove_index = int(input("Введите номер товара для удаления: ")) - 1
#                 if 0 <= item_to_remove_index < len(cart):
#                     removed_item = cart.pop(item_to_remove_index)
#                     print(f"Товар '{removed_item[0]}' удален.")
#                 else:
#                     print("Ошибка: некорректный номер товара.")
#             except ValueError:
#                 print("Ошибка: введите число.")

#     elif choice == "5":
#         if not cart:
#             print("Корзина пуста. Чек не сформирован.")
#         else:
#             print("Формирование чека...")
#             total = 0
#             with open("chek.txt", "w", encoding="utf-8") as f:
#                 f.write("--- Чек ---\n")
#                 for item in cart:
#                     f.write(f"{item[0]} — {item[1]} сом\n")
#                     total += item[1]
#                 f.write(f"ИТОГО: {total} сом\n")
#             print("Чек сформирован в файле 'chek.txt'.")
#         break # Завершение программы

#     elif choice == "0":
#         print("Выход из программы.")
#         break # Завершение программы

#     else:
#         print("Некорректный выбор. Пожалуйста, выберите действие из меню.")

# p
#         print("Некорректный выбор. Пожалуйста, roducts = {
#     "1": ("Ноутбук", 45000),
#     "2": ("Смартфон", 30000),
#     "3": ("Наушники", 5000),
#     "4": ("Монитор", 20000),
#     "5": ("Клавиатура", 3500),
#     "6": ("Мышка", 2500),
#     "7": ("Флешка 64GB", 1500),
# }

# cart = []

# while True:
#     print("\n--- Меню магазина ---")
#     print("1 — Показать товары")
#     print("2 — Добавить товар в корзину")
#     print("3 — Показать корзину")
#     print("4 — Удалить товар из корзины")
#     print("5 — Сформировать чек и выйти")
#     print("0 — Выход без покупки")

#     choice = input("Выберите действие: ")

#     if choice == "1":
#         print("\nДоступные товары:")
#         for key, value in products.items():
#             print(f"{key}. {value[0]} — {value[1]} сом")

#     elif choice == "2":
#         product_id = input("Введите номер товара для добавления в корзину: ")
#         if product_id in products:
#             cart.append(products[product_id])
#             print(f"Товар '{products[product_id][0]}' добавлен в корзину.")
#         else:
#             print("Ошибка: товара с таким номером нет.")

#     elif choice == "3":
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("\n--- Ваша корзина ---")
#             total = 0
#             for item in cart:
#                 print(f"{item[0]} — {item[1]} сом")
#                 total += item[1]
#             print(f"ИТОГО: {total} сом")

#     elif choice == "4":
#         if not cart:
#             print("Корзина пуста. Нечего удалять.")
#         else:
#             print("\n--- Ваша корзина ---")
#             for i, item in enumerate(cart):
#                 print(f"{i + 1}. {item[0]} — {item[1]} сом")

#             try:
#                 item_to_remove_index = int(input("Введите номер товара для удаления: ")) - 1
#                 if 0 <= item_to_remove_index < len(cart):
#                     removed_item = cart.pop(item_to_remove_index)
#                     print(f"Товар '{removed_item[0]}' удален.")
#                 else:
#                     print("Ошибка: некорректный номер товара.")
#             except ValueError:
#                 print("Ошибка: введите число.")

#     elif choice == "5":
#         if not cart:
#             print("Корзина пуста. Чек не сформирован.")
#         else:
#             print("Формирование чека...")
#             total = 0
#             with open("chek.txt", "w", encoding="utf-8") as f:
#                 f.write("--- Чек ---\n")
#                 for item in cart:
#                     f.write(f"{item[0]} — {item[1]} сом\n")
#                     total += item[1]
#                 f.write(f"ИТОГО: {total} сом\n")
#             print("Чек сформирован в файле 'chek.txt'.")
#         break # Завершение программы

#     elif choice == "0":
#         print("Выход из программы.")
#         break # Завершение программы

#     else:выберите действие из меню.")



                                                                   # 27.10.25

# print()
# input()


# def имя фунции ():
#     #код    

# имя функции()

# def say_hello():
#     print("Привет")

# say_hello()




# def greet(name):
#     print(f"Привет, {name}")


# greet("Азамат")
# greet("мирлан")
# greet("айбек")
# greet("исмар")
# greet("адилет")
# greet("Ома")


# def plus(a, b):
#     return a + b

# result = plus(3, 5)

# print(result)


# def greet(name = "Гость"):
#     print(f"Привет, {name}")

# greet()
# greet("Нинзя")


                    # задача



# (1)
# def greet (name):
#     print(f"Привет,{name}!")

# greet()
 



# (2)
# def square(number):
# return number ** 2


# input_number = 5
# result = square (input_number)
# print(f"Квадрат числа{input_number} равен {result}):


# (3)
# def factorial(n):
#     if n < 0:
#         return "Факториал не определен для отрицательных чисел"
#     elif n == 0:
#         return 1
#     else:
#         result = 1
#         for i in range(1, n + 1):
#             result *= i
#         return result

# print(factorial(5))


# (4)
# def count_vowels(input_string):
#     vowel_count = 0
#     vowels = "аоэиуыеёюя"
#     for char in input_string.lower():
#         if char in vowels:
#             vowel_count += 1
#     return vowel_count

# text = "Привет, как дела?"
# result = count_vowels(text)
# print(f"Количество гласных: {result}")


# (5)
# def find_max(numbers):
#     if not numbers:
#         return None
#     max_value = numbers[0]
#     for number in numbers[1:]:
#         if number > max_value:
#             max_value = number
#     return max_value

# my_list = [10, 5, 20, 8, 15]
# result = find_max(my_list)
# print(f"Максимальное значение в списке: {result}")

                            # задача2222



# products = {
#     1: {'name': 'Яблоки', 'price': 100},
#     2: {'name': 'Бананы', 'price': 150},
#     3: {'name': 'Апельсины', 'price': 120},
#     4: {'name': 'Мандарины', 'price': 90},
#     5: {'name': 'Киви', 'price': 200},
#     6: {'name': 'Груши', 'price': 110},
#     7: {'name': 'Виноград', 'price': 250}
# }
# cart = []

# while True:
#     print("\n Меню выбора:")
#     print("1 - показать список товаров")
#     print("2 - добавить товар в корзину")
#     print("3 - показать корзину")
#     print("4 - удалить товар из корзины")
#     print("5 - сформировать чек и выйти (записать покупку в файл chek.txt)")
#     print("0 - выйти без покупки")
    
#     choice = input("Выберите действие: ")
    
#     if choice == '1':
#         print("\n Список товаров:")
#         for num, product in products.items():
#             print(f"{num}: {product['name']} - {product['price']} сом.")
    
#     elif choice == '2':
#         try:
#             item_num = int(input("Введите номер товара, который хотите добавить: "))
#             if item_num in products:
#                 cart.append(products[item_num])
#                 print(f"{products[item_num]['name']} добавлен в корзину.")
#             else:
#                 print("Товара с таким номером не существует.")
#         except ValueError:
#             print("Неверный ввод. Пожалуйста, введите число.")
    
#     elif choice == '3':
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("\n Ваша корзина:")
#             total_sum = 0
#             for item in cart:
#                 print(f"{item['name']} - {item['price']} сом.")
#                 total_sum += item['price']
#             print(f"Общая сумма: {total_sum} сом.")
    
#     elif choice == '4':
#         if not cart:
#             print("Корзина пуста.")
#         else:
#             print("\n Список товаров в корзине:")
#             for i, item in enumerate(cart):
#                 print(f"{i+1}: {item['name']} - {item['price']} сом.")
#             try:
#                 item_to_remove = int(input("Введите номер товара для удаления: "))
#                 if 1 <= item_to_remove <= len(cart):
#                     removed_item = cart.pop(item_to_remove - 1)
#                     print(f"{removed_item['name']} удален из корзины.")
#                 else:
#                     print("Неверный номер товара.")
#             except (ValueError, IndexError):
#                 print("Неверный ввод. Пожалуйста, введите число из списка.")
    
#     elif choice == '5':
#         if not cart:
#             print("Корзина пуста. Чек не будет сформирован.")
#             break
        
#         total_sum = sum(item['price'] for item in cart)
        
#         with open("chek.txt", "w", encoding="utf-8") as f:
#             f.write("--- Чек магазина ---\n")
#             for item in cart:
#                 f.write(f"{item['name']} - {item['price']} сом.\n")
#             f.write(f"--------------------\n")
#             f.write(f"Итого: {total_sum} сом.\n")
        
#         print("Чек сформирован и сохранен в файл chek.txt.")
#         print("Спасибо за покупку!")
#         break
    
#     elif choice == '0':
#         print("Выход без покупки. До свидания!")
#         break
    
#     else:
#         print("Неверный выбор. Попробуйте снова.")


 # 28.10.2025

# def translate(word, lang="ru"):
#     if lang == "ru":
#         return "Привет"
#     elif lang == "en":
#         return "Hello"
#     elif lang == "kg":
#         return "Салам"
#     else:
#         return("Язык не поддерживает")
    
# print(translate("слово"))
# print(translate("word", lang = "en"))
# print(translate("соз", lang = "kg"))

   # 29.10.2025
