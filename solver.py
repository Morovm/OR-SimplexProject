"""Linear Programming solver for the furniture factory production planning problem."""

from typing import Any
from pulp import (
    LpMaximize,
    LpProblem,
    LpVariable,
    LpStatus,
    value,
)

PROBLEM_CONFIG: dict[str, Any] = {
    "products": {
        "x1": {"name": "Chair", "persian_name": "صندلی", "profit": 150_000},
        "x2": {"name": "Table", "persian_name": "میز", "profit": 400_000},
    },
    "constraints": {
        "wood": {
            "persian_name": "چوب",
            "coefficients": {"x1": 3, "x2": 8},
            "limit": 240,
            "unit": "kg",
        },
        "labor": {
            "persian_name": "نیروی کار",
            "coefficients": {"x1": 2, "x2": 4},
            "limit": 100,
            "unit": "ساعت",
        },
        "machine": {
            "persian_name": "ساعت ماشین",
            "coefficients": {"x1": 1.5, "x2": 3},
            "limit": 80,
            "unit": "ساعت",
        },
    },
}


def solve_lp(config: dict[str, Any] = PROBLEM_CONFIG) -> dict[str, Any]:
    """Solve the furniture factory LP problem.

    Args:
        config: Problem configuration dictionary with products and constraints.

    Returns:
        Dictionary with status, optimal values, objective value,
        shadow prices, and slack values.
    """
    prob = LpProblem("Furniture_Production_Planning", LpMaximize)

    x1 = LpVariable("x1_chairs", lowBound=0)
    x2 = LpVariable("x2_tables", lowBound=0)
    variables = {"x1": x1, "x2": x2}

    products = config["products"]
    prob += (
        products["x1"]["profit"] * x1 + products["x2"]["profit"] * x2,
        "Total_Profit",
    )

    constraints_config = config["constraints"]
    for name, spec in constraints_config.items():
        coeffs = spec["coefficients"]
        prob += (
            coeffs["x1"] * x1 + coeffs["x2"] * x2 <= spec["limit"],
            f"constraint_{name}",
        )

    prob.solve()

    status = LpStatus[prob.status]

    shadow_prices: dict[str, float] = {}
    slack_values: dict[str, float] = {}
    for name in constraints_config:
        constraint = prob.constraints[f"constraint_{name}"]
        shadow_prices[name] = constraint.pi if constraint.pi is not None else 0.0
        slack_values[name] = constraint.slack if constraint.slack is not None else 0.0

    return {
        "status": status,
        "x1": value(variables["x1"]) if status == "Optimal" else None,
        "x2": value(variables["x2"]) if status == "Optimal" else None,
        "objective_value": value(prob.objective) if status == "Optimal" else None,
        "shadow_prices": shadow_prices,
        "slack_values": slack_values,
        "config": config,
    }


if __name__ == "__main__":
    result = solve_lp()
    print(f"Status: {result['status']}")
    print(f"Chairs (x1): {result['x1']}")
    print(f"Tables (x2): {result['x2']}")
    print(f"Max Profit: {result['objective_value']:,.0f}")
