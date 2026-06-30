"""Tests for helloworld.main."""

from helloworld.main import greet


def test_greet_default() -> None:
    assert greet() == "Hello, World!"


def test_greet_custom_name() -> None:
    assert greet("Alice") == "Hello, Alice!"

def test_greet_no_name() -> None:
    assert greet("") == "Please try again with a name."