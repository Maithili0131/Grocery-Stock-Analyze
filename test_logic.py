
def get_recommendation(stock, weekly_sales):

    if weekly_sales == 0:
        return "No Recent Sales"

    days_of_stock = stock / (weekly_sales / 7)

    if days_of_stock > 30:
        return "Excess Stock"

    elif days_of_stock < 7:
        return "Low Stock"

    else:
        return "Healthy Stock"


# Test cases
test_cases = [
    (100, 0, "No Recent Sales"),
    (100, 10, "Excess Stock"),
    (5, 10, "Low Stock"),
    (20, 10, "Healthy Stock")
]

for stock, sales, expected in test_cases:

    actual = get_recommendation(stock, sales)

    assert actual == expected, (
        f"Failed: Expected {expected}, got {actual}"
    )

    print(f"PASSED: {expected}")

print("\nAll tests passed!")
