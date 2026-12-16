import csv
from datetime import date, datetime

# Compatible donor blood groups for each recipient blood group
COMPATIBLE_DONORS = {
    "O-": {"O-"},
    "O+": {"O-", "O+"},
    "A-": {"O-", "A-"},
    "A+": {"O-", "O+", "A-", "A+"},
    "B-": {"O-", "B-"},
    "B+": {"O-", "O+", "B-", "B+"},
    "AB-": {"O-", "A-", "B-", "AB-"},
    "AB+": {"O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"},
}


def is_blood_compatible(donor_group: str, required_group: str) -> bool:
    """Return True if donor_group can safely donate to required_group."""
    return donor_group in COMPATIBLE_DONORS.get(required_group, set())


def is_donor_eligible(donor: dict, reference_date: date) -> bool:
    """Check age, weight (>=50 kg), availability, and 90-day donation cooldown."""
    if donor.get("age_eligible") != "Yes" or donor.get("is_available") != "Yes":
        return False
    if float(donor.get("weight_kg", 0)) < 50:
        return False
    last_dt = datetime.strptime(donor["last_donation_date"], "%Y-%m-%d").date()
    return (reference_date - last_dt).days >= 90


def mask_phone_number(phone: str, accepted: bool) -> str:
    """Hide donor contact number until the donor accepts the blood request (US-11)."""
    if accepted:
        return phone
    return "XXXXXX" + phone[-4:] if len(phone) >= 4 else "XXXXXXXXXX"


def match_donors(donors: list, required_group: str, target_radius_km: float, reference_date: date) -> list:
    """Filter eligible, compatible donors willing to travel at least target_radius_km."""
    matched = []
    for d in donors:
        if (
            is_blood_compatible(d["blood_group"], required_group)
            and is_donor_eligible(d, reference_date)
            and float(d.get("preferred_radius_km", 0)) >= target_radius_km
        ):
            matched.append(d["donor_id"])
    return matched


def load_donors_csv(csv_path: str) -> list:
    """Load donor records from CSV."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
