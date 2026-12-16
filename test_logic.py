
import pandas as pd

def get_expiry_status(days):
    if days < 0:
        return "Expired"
    elif days <= 7:
        return "Expiring Soon"
    return "Safe"

def get_recommendation(row):
    if row["Expiry_Status"] == "Expired":
        return "Expired Product"
    if row["Damaged_Units"] > 0:
        return "Check Damaged Stock"
    if row["Expiry_Status"] == "Expiring Soon":
        return "Sell Before Expiry"
    if row["Units_Sold_7_Days"] == 0:
        return "No Recent Sales"
    if row["Days_of_Stock"] > 30:
        return "Excess Stock"
    if row["Days_of_Stock"] < 7:
        return "Low Stock"
    return "Healthy Stock"

# Test expiry status
assert get_expiry_status(-2) == "Expired"
assert get_expiry_status(5) == "Expiring Soon"
assert get_expiry_status(15) == "Safe"

print("PASSED: Expiry tests")

# Test damaged stock calculation
stock = 50
damaged_units = 5
available_stock = stock - damaged_units

assert available_stock == 45
print("PASSED: Damaged stock calculation")

# Test recommendations
test_cases = [
    (
        {
            "Expiry_Status": "Expired",
            "Damaged_Units": 0,
            "Units_Sold_7_Days": 10,
            "Days_of_Stock": 20
        },
        "Expired Product"
    ),
    (
        {
            "Expiry_Status": "Safe",
            "Damaged_Units": 3,
            "Units_Sold_7_Days": 10,
            "Days_of_Stock": 20
        },
        "Check Damaged Stock"
    ),
    (
        {
            "Expiry_Status": "Safe",
            "Damaged_Units": 0,
            "Units_Sold_7_Days": 0,
            "Days_of_Stock": float("nan")
        },
        "No Recent Sales"
    ),
]

for row, expected in test_cases:
    result = get_recommendation(row)
    assert result == expected, f"Expected {expected}, got {result}"

print("PASSED: Recommendation tests")
print("All tests passed!")
