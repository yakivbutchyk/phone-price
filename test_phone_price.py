import pytest
from phone_price import calculate_price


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