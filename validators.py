from datetime import datetime


def required_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def positive_int(value, field_name="Value"):
    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a whole number.")

    if number <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return number


def valid_date(value, field_name="Date"):
    try:
        return datetime.strptime(
            value.strip(), "%Y-%m-%d"
        ).date().isoformat()
    except ValueError:
        raise ValueError(f"{field_name} must use YYYY-MM-DD format.")


def valid_marks(value):
    try:
        marks = float(value)
    except ValueError:
        raise ValueError("Marks must be a valid number.")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    return round(marks, 2)
