import re

PHONE_PATTERN = r"^0[17]\d{8}$"

DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"


def is_valid_phone(phone):
    return re.match(PHONE_PATTERN, phone) is not None


def is_valid_date(date):
    if re.match(DATE_PATTERN, date) is None:
        return False
    year, month, day = date.split("-")
    return 1 <= int(month) <= 12 and 1 <= int(day) <= 31