BATTERY_RATE = 0.15
SCRATCHED_SCREEN_RATE = 0.1
BROKEN_SCREEN_RATE = 0.25


def calculate_price(base_price, battery, screen):
    if battery < 80:
        base_price -= base_price * BATTERY_RATE

    if screen == "ok":
        pass
    elif screen == "scratched":
        base_price -= base_price * SCRATCHED_SCREEN_RATE
    elif screen == "broken":
        base_price -= base_price * BROKEN_SCREEN_RATE
    else:
        print("не відомий стан екрану")

    return base_price
while True:
    try:
        base_price = float(input("яка базова ціна: "))
        if base_price > 0:
            break
        else:
            print("ціна не може бути від'ємною")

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