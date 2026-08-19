from langchain.tools import tool


@tool
def multiply(first_value: int, second_value: int) -> int:
    """Multiply two integers."""
    return first_value * second_value


@tool
def add(first_value: int, second_value: int) -> int:
    """Add two integers."""
    return first_value + second_value
