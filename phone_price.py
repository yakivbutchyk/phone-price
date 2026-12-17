BATTERY_DISCOUNT = 1500
SCRATCHED_SCREEN_DISCOUNT = 1000
BROKEN_SCREEN_DISCOUNT = 3000


def calculate_price(base_price, battery, screen):
    if battery < 80:
        base_price -= BATTERY_DISCOUNT

    if screen == "ok":
        pass
    elif screen == "scratched":
        base_price -= SCRATCHED_SCREEN_DISCOUNT
    elif screen == "broken":
        base_price -= BROKEN_SCREEN_DISCOUNT
    else:
        print("не відомий стан екрану")

    if base_price < 0:
        base_price = 0
    return base_price
while True:
    try:
        base_price = float(input("яка базова ціна: "))
        break

    except ValueError:
        print("Помилка: треба цифри")
while True:        
    try:    
        battery = float(input("яка ємність АКБ: "))
        if battery >= 0 and battery <= 100:
            break
        else:
            print("треба значення від 0 до 100")
            
    except ValueError:
        print("Помилка: треба цифри")       
while True:
    screen = input("який стан екрану: ").lower()
    if screen == "ok" or screen == "scratched" or screen == "broken":
        break
    else:
        print("тільки ok, scratched або broken")

final_price = calculate_price(base_price, battery, screen)
print(final_price)