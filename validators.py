import re

def is_valid_email(email):
  pattern = r"^[@\s]+@[^@\s].+\.[A-Za-z]{2,}$"
  return bool(re.match(pattern, email))
