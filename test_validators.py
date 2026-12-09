from validators import is_valid_email

def test_valid_email():
  assert is_valid_email("user@example.com")

def test_missing_at():
  assert not is_valid_email("userexample.com")

def test_missing_domain():
  assert not is_valid_email("user@")

def test_short_tld():
  assert not is_valid_email("user@example.c")
