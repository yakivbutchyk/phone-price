import pytest
from phone_price import calculate_price, save_result, load_result, Phone, make_report


def test_ok_screen_good_battery():
    assert calculate_price(10000, 90, "ok") == 10000


def test_weak_battery_ok_screen():
    assert calculate_price(10000, 79, "ok") == 8500


def test_boundary_battery_ok_screen():
    assert calculate_price(10000, 80, "ok") == 10000


def test_good_battery_scratched_screen():
    assert calculate_price(10000, 90, "scratched") == 9000


def test_good_battery_broken_screen():
    assert calculate_price(10000, 90, "broken") == 7500


def test_weak_battery_scratched_screen():
    assert calculate_price(10000, 70, "scratched") == 7650


def test_unknown_screen_raises_error():
    with pytest.raises(ValueError):
        calculate_price(10000, 90, "cracked")


def test_save_and_load_prices(tmp_path):
    file = tmp_path / "test_prices.csv"
    prices = [10000, 8500, 9000]
    save_result(prices, file)
    assert load_result(file) == prices


def test_phone_final_price():
    phone = Phone("iPhone XS", 10000, 70, "scratched")
    assert phone.final_price() == 7650


def test_phone_final_price_invalid_screen():
    phone = Phone("iPhone 14", 23000, 90, "cracked")
    with pytest.raises(ValueError, match="невідомий стан екрану"):
        phone.final_price()


def test_good_battery_dead_pixels_screen():
    assert calculate_price(10000, 90, "dead_pixels") == 8000


def test_make_report():
    phones = [
        Phone("iPhone 11", 11000, 67, "scratched"),
        Phone("iPhone 18 pro", 89000, 99, "broken"),
        Phone("iPhone 14", 23000, 90, "dead_pixels"),
    ]
    assert make_report(phones) == [
        "iPhone 18 pro: 66750.0",
        "iPhone 14: 18400.0",
        "iPhone 11: 8415.0",
    ]