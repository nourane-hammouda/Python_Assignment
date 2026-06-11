import pytest

from pricing.rules.threshold_discount_rule import ThresholdDiscountRule


class TestThresholdDiscountRule:
    def test_common_cases(self) -> None:
        rule = ThresholdDiscountRule(threshold=100.0, discount_amount=15.0)

        assert rule.apply(100.0) == 85.0
        assert rule.apply(150.0) == 135.0
        assert rule.apply(99.99) == 99.99

    def test_edge_cases(self) -> None:
        zero_threshold_rule = ThresholdDiscountRule(
            threshold=0.0, discount_amount=5.0
        )
        large_discount_rule = ThresholdDiscountRule(
            threshold=50.0, discount_amount=75.0
        )

        assert zero_threshold_rule.apply(3.0) == 0.0
        assert large_discount_rule.apply(50.0) == 0.0

        with pytest.raises(ValueError, match="threshold"):
            ThresholdDiscountRule(threshold=-1.0, discount_amount=10.0)
        with pytest.raises(ValueError, match="discount_amount"):
            ThresholdDiscountRule(threshold=100.0, discount_amount=-1.0)
        with pytest.raises(ValueError, match="subtotal"):
            ThresholdDiscountRule(threshold=100.0, discount_amount=10.0).apply(-1.0)
