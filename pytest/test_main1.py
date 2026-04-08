# Unit testing ensures that you get the expected outcome or reult from a small unit of code.
# It is a way to test the smallest part of your code, such as a function, to make sure it works as expected.
# In Python, we can use the built-in unittest module or third-party libraries like pytest to write and run unit tests.
import pytest
from main1 import add, divide


def test_add():
    assert add(2, 5) == 7, "Expected 2 + 5 should be 7"
    assert add(-1, 1) == 0, "Expected -1 + 1 should be 0"
    assert add(0, 0) == 0, "Expected 0 + 0 should be 0"


def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
        assert divide(10, 2) == 5, "Expected 10 / 2 should be 5"
