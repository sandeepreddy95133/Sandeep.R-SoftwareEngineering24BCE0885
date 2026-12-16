import os
import unittest
from datetime import date
from src.blood_matching import (
    is_blood_compatible,
    is_donor_eligible,
    mask_phone_number,
    match_donors,
    load_donors_csv,
)


class BloodMatchingTests(unittest.TestCase):
    def setUp(self):
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        csv_path = os.path.join(repo_root, "docs", "exp01-process-model", "datasets", "sample_donors.csv")
        self.donors = load_donors_csv(csv_path)
        self.ref_date = date(2026, 12, 16)

    def test_abo_rh_compatibility(self):
        self.assertTrue(is_blood_compatible("O-", "AB+"))
        self.assertTrue(is_blood_compatible("O-", "O-"))
        self.assertFalse(is_blood_compatible("O+", "O-"))
        self.assertFalse(is_blood_compatible("A+", "B+"))

    def test_ninety_day_eligibility_and_availability(self):
        # DNR-1003 donated 2026-11-05 (< 90 days before 2026-12-16)
        dnr_recent = next(d for d in self.donors if d["donor_id"] == "DNR-1003")
        self.assertFalse(is_donor_eligible(dnr_recent, self.ref_date))

        # DNR-1007 is marked unavailable
        dnr_unavail = next(d for d in self.donors if d["donor_id"] == "DNR-1007")
        self.assertFalse(is_donor_eligible(dnr_unavail, self.ref_date))

        # DNR-1002 donated 2026-06-18 (>= 90 days) and available
        dnr_ok = next(d for d in self.donors if d["donor_id"] == "DNR-1002")
        self.assertTrue(is_donor_eligible(dnr_ok, self.ref_date))

    def test_match_donors_o_negative_radius_15(self):
        matched = match_donors(self.donors, "O-", 15, self.ref_date)
        self.assertEqual(matched, ["DNR-1002", "DNR-1010"])

    def test_phone_masking_until_accepted(self):
        self.assertEqual(mask_phone_number("9876543210", accepted=False), "XXXXXX3210")
        self.assertEqual(mask_phone_number("9876543210", accepted=True), "9876543210")


if __name__ == "__main__":
    unittest.main()
