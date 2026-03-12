import re

def is_valid_currency_code(code, accepted_currencies):
    CURRENCY_CODE_REGEX = re.compile(r'^[A-Z]{3}$')
    return bool(CURRENCY_CODE_REGEX.match(code)) and code in accepted_currencies
