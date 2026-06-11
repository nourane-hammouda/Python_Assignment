from pricing.rules.pricing_rule import PricingRule


class FixedAmountDiscountRule(PricingRule):
    def __init__(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("amount must be greater than or equal to 0")
        self.amount = amount

    def apply(self, subtotal: float) -> float:
        if subtotal < 0:
            raise ValueError("subtotal must be greater than or equal to 0")

        return max(subtotal - self.amount, 0.0)
