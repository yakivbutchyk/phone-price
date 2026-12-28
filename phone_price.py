import csv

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


class Phone:
    def __init__(self, price, battery, screen):
        self.price = price
        self.battery = battery
        self.screen = screen

    def final_price(self):
        return calculate_price(self.price, self.battery, self.screen)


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

def save_result(prices, filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["phone", "price"])
        for i, price in enumerate(prices, start=1):
            writer.writerow([i, price])


def load_result(filename):
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        prices = []
        for row in reader:
            prices.append(float(row[1]))
        return prices


if __name__ == "__main__":
    count = ask_count()

    prices = []
    for i in range(count):
        base_price = ask_price()
        battery = ask_battery()
        screen = ask_screen()
        phone = Phone(base_price, battery, screen)
        final_price = phone.final_price()
        prices.append(final_price)
    for price in prices:
        print(price)
    total = sum(prices)
    print("Разом:",total)
    save_result(prices, "prices.csv")
    print(load_result("prices.csv"))