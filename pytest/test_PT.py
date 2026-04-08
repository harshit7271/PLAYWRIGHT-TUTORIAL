import pytest
from parameterized_testing import is_prime


@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (10, False),
    (13, True),
    (15, False),
])
def test_is_prime(number, expected):
    assert is_prime(number) == expected, f"{number} should be {expected}"
