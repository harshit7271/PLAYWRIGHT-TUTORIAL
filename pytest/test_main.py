from main import get_weather


def test_get_weather():
    # assert is ismply gionna tell if something is true or false
    assert get_weather(21) == "It's warm outside!"
    assert get_weather(15) == "It's cold outside!"
