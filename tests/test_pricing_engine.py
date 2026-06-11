from pricing.models.line_item import LineItem
from pricing.rules.no_discount_rule import NoDiscountRule
from pricing.models.order import Order
from pricing.pricing_engine import PricingEngine
from pricing.rules.fixed_amount_discount_rule import FixedAmountDiscountRule
from pricing.rules.percentage_discount_rule import PercentageDiscountRule


class TestPricingEngine:
    def test_common_cases(self) -> None:
        order = Order(
            items=[
                LineItem(name="book", unit_price=10.0, quantity=2),
                LineItem(name="pen", unit_price=2.5, quantity=4),
            ]
        )
        assert PricingEngine.calculate_subtotal(order) == 30.0
        assert PricingEngine(rule=NoDiscountRule()).calculate_total(order) == 30.0
        assert PricingEngine(rule=PercentageDiscountRule(10)).calculate_total(order) == 27.0

    def test_edge_cases(self) -> None:
        empty_order = Order(items=[])
        discounted_order = Order(
            items=[LineItem(name="bag", unit_price=20.0, quantity=1)]
        )

        assert PricingEngine.calculate_subtotal(empty_order) == 0.0
        assert PricingEngine(rule=NoDiscountRule()).calculate_total(empty_order) == 0.0
        assert (
            PricingEngine(rule=FixedAmountDiscountRule(50.0)).calculate_total(
                discounted_order
            )
            == 0.0
        )


def test_smoke_no_discount_rule() -> None:
    item_data = {"name": "book", "unit_price": 10.0, "quantity": 2}
    order = Order(items=[LineItem(**item_data)])
    engine = PricingEngine(rule=NoDiscountRule())
    assert engine.calculate_total(order) == 20.0
