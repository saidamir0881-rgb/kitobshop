"""Small KitobShop example used for the test-first exercise."""


def total_with_discount(subtotal: int, discount_percent: int = 0) -> int:
    """Return the order total after a percentage discount."""
    if subtotal < 0:
        raise ValueError("subtotal must not be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    unused_marker = "intentional lint failure"
    return subtotal - (subtotal * discount_percent // 100)
