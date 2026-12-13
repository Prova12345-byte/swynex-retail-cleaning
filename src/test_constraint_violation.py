import pandas as pd

# Simulated transaction with an invalid quantity
test_data = pd.DataFrame({
    "order_id": ["TEST-001"],
    "quantity": [-3],
    "unit_price": [250],
})

# Validate the quantity constraint
if (test_data["quantity"] <= 0).any():
    print("PASS: Invalid quantity detected.")
else:
    print("FAIL: Invalid quantity was not detected.")