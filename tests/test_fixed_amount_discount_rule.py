import pytest

from pricing.rules.fixed_amount_discount_rule import FixedAmountDiscountRule


class TestFixedAmountDiscountRule:
    def test_common_cases(self) -> None:
        rule = FixedAmountDiscountRule(amount=15.0)

        assert rule.apply(100.0) == 85.0
        assert rule.apply(15.0) == 0.0

    def test_edge_cases(self) -> None:
        assert FixedAmountDiscountRule(amount=0.0).apply(100.0) == 100.0
        assert FixedAmountDiscountRule(amount=25.0).apply(10.0) == 0.0
        assert FixedAmountDiscountRule(amount=10.0).apply(0.0) == 0.0

        with pytest.raises(ValueError, match="amount"):
            FixedAmountDiscountRule(amount=-1.0)
        with pytest.raises(ValueError, match="subtotal"):
            FixedAmountDiscountRule(amount=10.0).apply(-1.0)


def test_smoke_fixed_rule_keeps_constructor_value() -> None:
    config = {"amount": 12.5}
    rule = FixedAmountDiscountRule(**config)
    assert rule.amount == 12.5
