# Python Exercise Template

This repository contains a **small coding exercise**.

## Goal of the exercise

Build and test a small pricing system using object-oriented design.

**Note:** You may use online resources or AI tools (though this is neither required nor particularly encouraged). 
Be prepared to discuss your implementation in detail during the interview, and to explain and justify your choices as if the work were entirely your own.

## Business context

A shop computes an order total from line items.

A pricing rule can transform the subtotal into a final total.

- The system already has a `PricingEngine` that accepts any rule inheriting from `PricingRule`.
- Two rule classes are intentionally incomplete:
    - `PercentageDiscountRule`
    - `FixedAmountDiscountRule`

Your work is to implement these classes and test them correctly.

## What you need to do

1. Implement the missing methods in:
    - `pricing/percentage_discount_rule.py`
    - `pricing/fixed_amount_discount_rule.py`
2. Complete tests in:
    - `tests/test_percentage_discount_rule.py`
    - `tests/test_fixed_amount_discount_rule.py`
    - `tests/test_pricing_engine.py`
3. Add at least one additional rule class that **inherits from `PricingRule`**.
    - Place it in its own file (same style as the template)
    - Example ideas: `CapAtMinimumRule`, `BuyOneGetOneRule`, `ThresholdDiscountRule`
4. Add tests for your additional rule.
5. Add `pylint` dependency and run it on your code to ensure good code quality.
6. Fill in the "Candidate section" below with instructions on how to run the program, run tests, and explain your design choices.

## Functional expectations

- `PercentageDiscountRule(10)` means 10% off (100 -> 90)
- `FixedAmountDiscountRule(15)` means subtract 15 (100 -> 85)
- Totals should never be negative
- Invalid inputs should be handled clearly

---

## Candidate section (to fill)

### How to run the program (including setup instructions if needed)
Create and activate a virtual environment, then install the dependencies:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Run the demo program:
```bash
python main.py
```

### How to run tests
Run the test suite with:
```bash
pytest
```

Run pylint with:
```bash
pylint pricing tests main.py --persistent=no --disable=missing-module-docstring,missing-class-docstring,missing-function-docstring,too-few-public-methods
```

### Design choices
I kept the design simple: `PricingEngine` calculates the subtotal, then applies the rule it receives. This makes it easy to add a new discount rule without changing the engine.
Each rule checks its own inputs. Percentages must be between 0 and 100, fixed amounts cannot be negative, and negative subtotals are rejected with a `ValueError`. The rules also make sure the final total never goes below zero.
I added `ThresholdDiscountRule` as the extra rule. It applies a fixed discount only when the subtotal reaches a minimum amount, which is a common pricing rule in shops.
I also kept `pricing/rules/` and `pricing/models/` as packages and removed the old flat helper modules that had the same names, because they made imports less clear for Python and pylint.

### What I would improve with more time
With more time, I would validate `LineItem` and `Order` too, for example to reject negative prices or quantities before calculating the subtotal. For a real payment system, I would also use `Decimal` instead of `float`.
