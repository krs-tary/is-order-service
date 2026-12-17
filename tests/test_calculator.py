import json
import unittest
from pathlib import Path

from services.calculator import calculate_order_total as total
from services.exporter import generate_revenue_report as report


def ticket(price, qty=1, status="completed", promo=None):
    return {"items": [{"price": price, "qty": qty}], "status": status, "promo": promo}


class OrderTests(unittest.TestCase):
    def test_empty_batch(self):
        self.assertEqual(report([]), dict(orders_processed=0, total_revenue=0, average_check=0))

    def test_empty_cart(self):
        self.assertEqual(report([dict(items=[], status="completed")])["orders_processed"], 0)

    def test_canceled(self):
        self.assertEqual(report([ticket(18000, 2, "canceled")])["total_revenue"], 0)

    def test_pending(self):
        self.assertEqual(report([ticket(200, status="pending")])["orders_processed"], 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            total(ticket(-500))

    def test_bad_order_skipped(self):
        self.assertEqual(report([ticket(-1), ticket(50)])["average_check"], 60)

    def test_discount_threshold(self):
        self.assertEqual(total(ticket(5000)), 6000)
        self.assertEqual(total(ticket(5000.01)), 5400.01)

    def test_discount_before_tax(self):
        self.assertEqual(total(ticket(3000, 2)), 5400 + 1080)

    def test_source_data(self):
        path = Path(__file__).resolve().parents[1] / "data" / "orders.json"
        orders = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(report(orders), dict(orders_processed=2, total_revenue=46980,
                                              average_check=23490))

    def test_promo(self):
        self.assertEqual(total(ticket(10000, promo="PROMO2026")), 9000)
        self.assertEqual(total(ticket(9999, promo="PROMO2026")), 10798.92)
        self.assertEqual(total(ticket(10000, promo="OTHER")), 10800)
