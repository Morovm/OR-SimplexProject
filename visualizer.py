"""Feasible region visualization for the furniture factory LP problem."""

import os
from typing import Any

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from scipy.optimize import linprog


def _find_corner_points(config: dict[str, Any]) -> list[tuple[float, float]]:
    """Find all vertices of the feasible region by intersecting constraint boundaries.

    Args:
        config: Problem configuration dictionary.

    Returns:
        List of (x1, x2) tuples representing feasible corner points.
    """
    constraints = config["constraints"]
    lines: list[tuple[float, float, float]] = []
    for spec in constraints.values():
        a1 = spec["coefficients"]["x1"]
        a2 = spec["coefficients"]["x2"]
        b = spec["limit"]
        lines.append((a1, a2, b))

    lines.append((1, 0, 0))  # x1 = 0
    lines.append((0, 1, 0))  # x2 = 0

    corners: list[tuple[float, float]] = []
    n = len(lines)
    for i in range(n):
        for j in range(i + 1, n):
            a = np.array([[lines[i][0], lines[i][1]],
                          [lines[j][0], lines[j][1]]])
            b = np.array([lines[i][2], lines[j][2]])
            if abs(np.linalg.det(a)) < 1e-10:
                continue
            point = np.linalg.solve(a, b)
            x1_val, x2_val = point[0], point[1]
            if x1_val < -1e-9 or x2_val < -1e-9:
                continue
            feasible = True
            for a1, a2, limit in lines[:len(constraints)]:
                if a1 * x1_val + a2 * x2_val > limit + 1e-9:
                    feasible = False
                    break
            if feasible:
                corners.append((round(x1_val, 4), round(x2_val, 4)))

    unique: list[tuple[float, float]] = []
    for pt in corners:
        if not any(abs(pt[0] - u[0]) < 1e-6 and abs(pt[1] - u[1]) < 1e-6 for u in unique):
            unique.append(pt)

    if unique:
        cx = sum(p[0] for p in unique) / len(unique)
        cy = sum(p[1] for p in unique) / len(unique)
        unique.sort(key=lambda p: np.arctan2(p[1] - cy, p[0] - cx))

    return unique


def plot_feasible_region(
    result: dict[str, Any],
    output_path: str = "output/feasible_region.png",
) -> str:
    """Plot the feasible region, constraint lines, corner points, and optimal solution.

    Args:
        result: Solution dictionary from solver.solve_lp().
        output_path: File path to save the plot.

    Returns:
        The output file path.
    """
    config = result["config"]
    constraints = config["constraints"]

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    fig, ax = plt.subplots(1, 1, figsize=(10, 8))

    x1_max_display = 90
    x2_max_display = 90
    x1_range = np.linspace(0, x1_max_display, 400)

    colors = ["#2196F3", "#FF9800", "#4CAF50"]
    constraint_items = list(constraints.items())
    for idx, (name, spec) in enumerate(constraint_items):
        a1 = spec["coefficients"]["x1"]
        a2 = spec["coefficients"]["x2"]
        b = spec["limit"]
        if a2 != 0:
            x2_line = (b - a1 * x1_range) / a2
            label = f'{spec["persian_name"]}: {a1}x₁ + {a2}x₂ ≤ {b}'
            ax.plot(x1_range, x2_line, color=colors[idx], linewidth=2, label=label)
        else:
            ax.axvline(x=b / a1, color=colors[idx], linewidth=2, label=f'{spec["persian_name"]}')

    corners = _find_corner_points(config)

    if corners:
        polygon = Polygon(corners, alpha=0.25, color="#9C27B0", label="ناحیه شدنی")
        ax.add_patch(polygon)

    for pt in corners:
        ax.plot(pt[0], pt[1], "ko", markersize=6, zorder=5)
        ax.annotate(
            f"({pt[0]:.1f}, {pt[1]:.1f})",
            xy=pt,
            textcoords="offset points",
            xytext=(8, 8),
            fontsize=8,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="gray", alpha=0.8),
        )

    if result["status"] == "Optimal" and result["x1"] is not None:
        ax.plot(
            result["x1"], result["x2"],
            marker="*", color="red", markersize=20, zorder=10,
            label=f'نقطه بهینه ({result["x1"]:.1f}, {result["x2"]:.1f})',
        )

    ax.set_xlim(0, x1_max_display)
    ax.set_ylim(0, x2_max_display)
    ax.set_xlabel("x₁ (صندلی - Chair)", fontsize=12)
    ax.set_ylabel("x₂ (میز - Table)", fontsize=12)
    ax.set_title("ناحیه شدنی و نقطه بهینه", fontsize=14, fontweight="bold")
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_aspect("equal")

    plt.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    return output_path


if __name__ == "__main__":
    from solver import solve_lp
    res = solve_lp()
    path = plot_feasible_region(res)
    print(f"Plot saved to: {path}")
