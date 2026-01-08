from utils.validators import is_email_valid


def test_email_valid():
    assert is_email_valid('user@example.com')


def test_email_invalid():
    assert not is_email_valid('userexample.com')
    assert not is_email_valid('user@com')
    assert not is_email_valid('')