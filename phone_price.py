import csv

BATTERY_RATE = 0.15
SCREEN_RATES = {
    "ok": 0,
    "scratched": 0.1,
    "broken": 0.25,
    "dead_pixels": 0.2,
}


def calculate_price(base_price, battery, screen):
    if battery < 80:
        base_price -= base_price * BATTERY_RATE

    if screen not in SCREEN_RATES:
        raise ValueError("невідомий стан екрану")
    base_price = base_price * (1 - SCREEN_RATES[screen])
    return base_price


class Phone:
    def __init__(self, model, price, battery, screen):
        self.model = model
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
        if screen in SCREEN_RATES:
            return screen
        else:
            print("тільки: " + ", ".join(SCREEN_RATES))


def save_result(prices, filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["phone", "price"])
        for i, price in enumerate(prices, start=1):
            writer.writerow([i, price])


def make_report(phones):
    sorted_phones = sorted(phones, key=lambda p: p.final_price(), reverse=True)
    lines = []
    for phone in sorted_phones:
        lines.append(f"{phone.model}: {phone.final_price()}")
    return lines


def load_result(filename):
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        prices = []
        for row in reader:
            prices.append(float(row[1]))
        return prices


def ask_model():
    while True:
        model = input("яка модель телефону: ").strip()
        if model:
            return model
        print("Модель не може бути порожньою")


if __name__ == "__main__":
    count = ask_count()

    prices = []
    phones = []
    for i in range(count):
        model = ask_model()
        base_price = ask_price()
        battery = ask_battery()
        screen = ask_screen()
        phone = Phone(model, base_price, battery, screen)
        phones.append(phone)
        final_price = phone.final_price()
        prices.append(final_price)
    total = sum(prices)
    print("Разом:",total)
    save_result(prices, "prices.csv")
    print(load_result("prices.csv"))
    print("Звіт:")
    for line in make_report(phones):
        print(line)