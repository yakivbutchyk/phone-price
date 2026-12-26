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
        raise ValueError("невідомий стан екрану")

    return base_price


def ask_count():
    while True:
        try:
            count = int(input("кількість телефонів: "))
            if count > 0:
                return count
            else:
                print("кількість не може бути меншою за 1")
        except ValueError:
            print("Помилка: треба ціле число")


def ask_price(): 
    while True:
        try:
            base_price = float(input("яка базова ціна: "))
            if base_price > 0:
                return base_price
            else:
                print("ціна має бути більше 0")
        except ValueError:
            print("Помилка: треба число")


def ask_battery():
    while True:        
        try:    
            battery = float(input("яка ємність АКБ: "))
            if battery >= 0 and battery <= 100:
                return battery
            else:
                print("треба значення від 0 до 100")
        except ValueError:
            print("Помилка: треба цифри")       


def ask_screen():
    while True:
        screen = input("який стан екрану: ").lower()
        if screen == "ok" or screen == "scratched" or screen == "broken":
            return screen
        else:
            print("тільки ok, scratched або broken")

if __name__ == "__main__":
    count = ask_count()

    prices = []
    for i in range(count):
        base_price = ask_price()
        battery = ask_battery()
        screen = ask_screen()
        final_price = calculate_price(base_price, battery, screen)
        prices.append(final_price)
    for price in prices:
        print(price)
    total = sum(prices)
    print("Разом:",total)