import json
from pathlib import Path

from services.exporter import generate_revenue_report


def main():
    source = Path(__file__).parent / "data" / "orders.json"
    orders = json.loads(source.read_text(encoding="utf-8"))
    print("Сводный отчёт по выручке:", generate_revenue_report(orders))


if __name__ == "__main__":
    main()
