"""Small synthetic examples, independent of the original customer dataset."""
import unittest

from clean_data import clean


def customer(key, total):
    return dict(customerID=key, TotalCharges=total, Churn=" No ", Contract="One year")


class CleaningTests(unittest.TestCase):
    def test_missing_charges_and_labels(self):
        rows = [customer("001", "10"), customer("002", " "), customer("003", "21")]
        self.assertEqual(clean(rows), 1)
        self.assertEqual(rows[1]["TotalCharges"], "15.5")
        self.assertEqual(rows[0]["customerID"], "001")
        self.assertEqual(rows[0]["Churn"], "No")

    def test_rejects_duplicates(self):
        with self.assertRaises(ValueError):
            clean([customer("a", "20"), customer("a", "30")])

    def test_rejects_invalid_totals(self):
        for total in ["", "NaN", "invalid", "-1"]:
            with self.subTest(total=total), self.assertRaises(ValueError):
                clean([customer("a", total)])
