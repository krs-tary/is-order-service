from decimal import Decimal, ROUND_HALF_UP

VAT = Decimal("0.20")
CENT = Decimal("0.01")


def calculate_order_total(order: dict) -> float:
    """Сумма в рублях. Некорректная цена отклоняет весь заказ."""
    amount = Decimal(0)
    for line in order.get("items", []):
        price = Decimal(str(line["price"]))
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        amount += price * line["qty"]

    rate = Decimal("0.10") if amount > 5000 else Decimal(0)
    if amount >= 10000 and order.get("promo") == "PROMO2026":
        rate += Decimal("0.15")
    net = amount * (1 - rate)
    tax = net * VAT
    return float((net + tax).quantize(CENT, rounding=ROUND_HALF_UP))
