from dataclasses import dataclass
from typing import Iterable, Dict, Any

@dataclass
class CounterpartyRule:
    """Defines collateral rules for a counterparty."""
    threshold: float = 0.0
    minimum_transfer_amount: float = 0.0
    haircut: float = 0.0


def calculate_required_collateral(positions: Iterable[Dict[str, Any]], rules: Dict[str, CounterpartyRule]) -> Dict[str, Dict[str, float]]:
    """Calculate collateral requirements for a set of positions.

    Parameters
    ----------
    positions:
        Iterable of position dictionaries with keys ``counterparty`` and ``exposure``.
    rules:
        Mapping from counterparty identifier to :class:`CounterpartyRule`.

    Returns
    -------
    dict
        Mapping of counterparty to dictionaries containing net exposure and
        required collateral.
    """
    exposures: Dict[str, float] = {}
    for pos in positions:
        cp = pos.get("counterparty")
        if cp is None:
            raise KeyError("Position missing 'counterparty'")
        exposure = float(pos.get("exposure", 0.0))
        exposures[cp] = exposures.get(cp, 0.0) + exposure

    results: Dict[str, Dict[str, float]] = {}
    for cp, exposure in exposures.items():
        rule = rules.get(cp, CounterpartyRule())
        net = exposure - rule.threshold
        if net <= 0:
            required = 0.0
        else:
            if net < rule.minimum_transfer_amount:
                required = 0.0
            else:
                if rule.haircut >= 1:
                    required = float("inf")
                else:
                    required = net / (1 - rule.haircut)
        results[cp] = {"net_exposure": exposure, "required_collateral": required}

    return results
