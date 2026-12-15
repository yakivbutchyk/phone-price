def calculate_price(base_price, battery, screen):
    if battery < 80:
        base_price -= 350

    if screen == "ok":
        base_price += 0
    elif screen == "scratched":
        base_price -= 100
    elif screen == "broken":
        base_price -= 200
    else:
        print("не відомий стан екрану")

    if base_price < 0:
        base_price = 0
    return base_price
try:
    base_price = float(input("яка базова ціна: "))
    battery = float(input("яка ємність АКБ: "))
    screen = input("який стан екрану: ")

    final_price = calculate_price(base_price, battery, screen)
    print(final_price)
except ValueError:
    print("Помилка: треба цифри")