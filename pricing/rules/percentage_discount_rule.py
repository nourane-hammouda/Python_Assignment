from pricing.rules.pricing_rule import PricingRule


class PercentageDiscountRule(PricingRule):
    def __init__(self, percent: float) -> None:
        if percent < 0 or percent > 100:
            raise ValueError("percent must be between 0 and 100")
        self.percent = percent

    def apply(self, subtotal: float) -> float:
        if subtotal < 0:
            raise ValueError("subtotal must be greater than or equal to 0")

        discount = subtotal * self.percent / 100
        return max(subtotal - discount, 0.0)
