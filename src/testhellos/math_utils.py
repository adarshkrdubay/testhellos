from numbers import Real


def _validate_number(value: Real, name: str) -> None:
    """Validate that a value is a real number, excluding booleans."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")


def add(a: Real, b: Real) -> Real:
    """Return the sum of two numbers."""
    _validate_number(a, "a")
    _validate_number(b, "b")
    return a + b


def subtract(a: Real, b: Real) -> Real:
    """Return the difference between two numbers."""
    _validate_number(a, "a")
    _validate_number(b, "b")
    return a - b


def multiply(a: Real, b: Real) -> Real:
    """Return the product of two numbers."""
    _validate_number(a, "a")
    _validate_number(b, "b")
    return a * b


def divide(a: Real, b: Real) -> float:
    """Divide two numbers. Raise ValueError if divisor is zero."""
    _validate_number(a, "a")
    _validate_number(b, "b")

    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b
