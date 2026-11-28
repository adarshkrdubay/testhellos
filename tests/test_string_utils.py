from testhellos import (
    reverse_string,
    count_words,
    capitalize_words
)


def test_reverse_string():
    assert reverse_string("hello") == "olleh"


def test_count_words():
    assert count_words("Hello Python World") == 3


def test_empty_string():
    assert count_words("") == 0


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"


def test_reverse_empty_string():
    assert reverse_string("") == ""