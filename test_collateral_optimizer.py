import math
from collateral_optimizer import CounterpartyRule, calculate_required_collateral


def test_basic_collateral():
    positions = [
        {"counterparty": "A", "exposure": 120},
        {"counterparty": "A", "exposure": -20},
        {"counterparty": "B", "exposure": 80},
    ]
    rules = {
        "A": CounterpartyRule(threshold=50, minimum_transfer_amount=10, haircut=0.1),
        "B": CounterpartyRule(threshold=0, minimum_transfer_amount=0, haircut=0),
    }
    result = calculate_required_collateral(positions, rules)
    assert set(result.keys()) == {"A", "B"}
    assert math.isclose(result["A"]["required_collateral"], 50 / (1 - 0.1))
    assert result["B"]["required_collateral"] == 80
