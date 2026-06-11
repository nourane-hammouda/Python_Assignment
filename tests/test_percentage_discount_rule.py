import pytest

from pricing.rules.percentage_discount_rule import PercentageDiscountRule


class TestPercentageDiscountRule:
    def test_common_cases(self) -> None:
        rule = PercentageDiscountRule(percent=10)

        assert rule.apply(100.0) == 90.0
        assert rule.apply(50.0) == 45.0

    def test_edge_cases(self) -> None:
        assert PercentageDiscountRule(percent=0).apply(100.0) == 100.0
        assert PercentageDiscountRule(percent=100).apply(100.0) == 0.0
        assert PercentageDiscountRule(percent=25).apply(0.0) == 0.0

        with pytest.raises(ValueError, match="percent"):
            PercentageDiscountRule(percent=-1)
        with pytest.raises(ValueError, match="percent"):
            PercentageDiscountRule(percent=101)
        with pytest.raises(ValueError, match="subtotal"):
            PercentageDiscountRule(percent=10).apply(-1.0)


def test_smoke_percentage_rule_keeps_constructor_value() -> None:
    rule = PercentageDiscountRule(percent=10)
    assert rule.percent == 10
