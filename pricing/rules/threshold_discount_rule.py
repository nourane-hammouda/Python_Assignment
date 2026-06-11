from pricing.rules.pricing_rule import PricingRule


class ThresholdDiscountRule(PricingRule):
    def __init__(self, threshold: float, discount_amount: float) -> None:
        if threshold < 0:
            raise ValueError("threshold must be greater than or equal to 0")
        if discount_amount < 0:
            raise ValueError("discount_amount must be greater than or equal to 0")

        self.threshold = threshold
        self.discount_amount = discount_amount

    def apply(self, subtotal: float) -> float:
        if subtotal < 0:
            raise ValueError("subtotal must be greater than or equal to 0")
        if subtotal < self.threshold:
            return subtotal
        return max(subtotal - self.discount_amount, 0.0)
