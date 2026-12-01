import unittest
from app import app, calculate_credit_interest

class TestCreditInterest(unittest.TestCase):
    def test_valid_calculation(self):
        self.assertEqual(calculate_credit_interest(10000, 15), 1500.0)

    def test_zero_amount_boundary(self):
        self.assertEqual(calculate_credit_interest(0, 10), 0.0)

    def test_negative_amount_raises_exception(self):
        with self.assertRaises(ValueError):
            calculate_credit_interest(-500, 10)

    def test_web_endpoint(self):
        client = app.test_client()
        resp = client.get('/?amount=20000&rate=10')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()['interest'], 2000.0)

        resp_err = client.get('/?amount=-100&rate=10')
        self.assertEqual(resp_err.status_code, 400)

if __name__ == '__main__':
    unittest.main()
