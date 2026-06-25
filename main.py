"""Entry point: solves the LP problem and generates the feasible region plot."""

import sys
import io

if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from solver import solve_lp
from visualizer import plot_feasible_region


def main() -> None:
    """Run the full pipeline: solve the LP and visualize the feasible region."""
    result = solve_lp()

    if result["status"] != "Optimal":
        print(f"❌ مسئله حل نشد — وضعیت: {result['status']}")
        return

    plot_feasible_region(result)

    x1 = result["x1"]
    x2 = result["x2"]
    z = result["objective_value"]

    print(f"✅ مسئله حل شد")
    print(f"📊 تعداد صندلی: {x1:.0f} عدد")
    print(f"🪑 تعداد میز: {x2:.0f} عدد")
    print(f"💰 سود بهینه: {z:,.0f} تومان")


if __name__ == "__main__":
    main()
