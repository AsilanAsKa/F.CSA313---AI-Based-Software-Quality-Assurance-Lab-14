import pytest

from validators import is_valid_email, password_strength


# Email specification tests

def test_valid_email():
    assert is_valid_email("user@example.com") is True


def test_email_without_at_is_invalid():
    assert is_valid_email("userexample.com") is False


def test_email_with_multiple_at_is_invalid():
    assert is_valid_email("user@@example.com") is False


def test_email_without_dot_after_at_is_invalid():
    assert is_valid_email("user@example") is False


def test_email_with_empty_local_part_is_invalid():
    assert is_valid_email("@example.com") is False


def test_test_com_domain_is_rejected():
    assert is_valid_email("user@test.com") is False


# Password specification tests

def test_password_shorter_than_eight_is_weak():
    assert password_strength("abc1234") == "weak"


def test_password_eight_or_more_without_digit_is_medium():
    assert password_strength("abcdefgh") == "medium"


def test_password_eight_or_more_without_letter_is_medium():
    assert password_strength("12345678") == "medium"


def test_password_with_letter_and_digit_is_strong():
    assert password_strength("abc12345") == "strong"
