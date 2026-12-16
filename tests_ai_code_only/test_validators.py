from validators import is_valid_email, password_strength


# Tests based only on the current implementation

def test_email_without_at_is_invalid():
    assert is_valid_email("userexample.com") is False


def test_email_with_multiple_at_is_accepted_by_current_code():
    assert is_valid_email("user@@example.com") is True


def test_email_without_dot_is_accepted_by_current_code():
    assert is_valid_email("user@example") is True


def test_email_with_empty_local_part_is_accepted_by_current_code():
    assert is_valid_email("@example.com") is True


def test_test_com_domain_is_rejected():
    assert is_valid_email("user@test.com") is False


def test_valid_email_is_accepted():
    assert is_valid_email("user@example.com") is True


def test_short_password_is_weak():
    assert password_strength("abc1234") == "weak"


def test_password_without_digit_is_medium():
    assert password_strength("abcdefgh") == "medium"


def test_password_without_letter_is_medium():
    assert password_strength("12345678") == "medium"


def test_password_with_letter_and_digit_is_strong():
    assert password_strength("abc12345") == "strong"
