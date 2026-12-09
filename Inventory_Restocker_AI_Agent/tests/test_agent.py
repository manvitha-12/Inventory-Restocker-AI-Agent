import unittest
from agent import InventoryAgent

class InventoryAgentTests(unittest.TestCase):
    def setUp(self):
        self.agent = InventoryAgent()
        self.product = {
            "current_stock": 10, "daily_sales": 3, "lead_time": 2,
            "safety_days": 2, "target_days": 10, "supplier": "Test Supplier"
        }

    def test_reorder_when_stock_at_reorder_point(self):
        result = self.agent.evaluate(self.product)
        self.assertEqual(result["status"], "REORDER")
        self.assertEqual(result["reorder_point"], 12)
        self.assertEqual(result["reorder_quantity"], 20)

    def test_healthy_stock(self):
        self.product["current_stock"] = 50
        result = self.agent.evaluate(self.product)
        self.assertEqual(result["status"], "HEALTHY")
        self.assertEqual(result["reorder_quantity"], 0)

    def test_reorder_quantity_never_negative(self):
        self.product["current_stock"] = 100
        result = self.agent.evaluate(self.product)
        self.assertGreaterEqual(result["reorder_quantity"], 0)

if __name__ == "__main__":
    unittest.main()
