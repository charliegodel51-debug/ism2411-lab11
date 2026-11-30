python3 customers.py
Desktop/
└── week11/
    └── customers.py
d ~/Desktop/week11

cat > customers.py <<'PY'
# ISM2411 Lab 11 - Customer Dictionary & Lookup

# REFLECTION 1:
# I would use .get() when I am not sure if a key exists because it
# prevents errors and lets me provide a default value. I would use
# bracket notation when I know the key exists and need its value.
# My rule of thumb is to use .get() for optional information and
# brackets for information that should always be there.

# REFLECTION 2:
# Exercise 8 reminds me of SUMIF in Excel because both add numbers
# based on categories. Python is more useful for large datasets
# because it can automatically process many records and categories
# without having to create formulas for each one.


# EXERCISE 1 - One Customer

customer = {
    "name": "Alice",
    "email": "alice@email.com",
    "tier": "gold",
    "ytd_spend": 1250
}

print("EXERCISE 1")

print("Name:", customer["name"])
print("Email:", customer["email"])
print("Tier:", customer["tier"])
print("YTD Spend:", customer["ytd_spend"])

print("Full Customer Dictionary:", customer)


# EXERCISE 2 - Update and Add

print("\nEXERCISE 2")

customer["phone"] = "555-123-4567"
print("After adding phone:", customer)

customer["tier"] = "platinum"
print("After updating tier:", customer)

del customer["email"]
print("After deleting email:", customer)


# EXERCISE 3 - Safe Lookup

print("\nEXERCISE 3")

print(customer.get("email", "no email on file"))

try:
    print(customer["email"])
except KeyError:
    print("KeyError: email does not exist")


# EXERCISE 4 - Iterate

print("\nEXERCISE 4")

for key, value in customer.items():
    print(f"{key}: {value}")

# Without .items(), the loop only gives us the dictionary keys.
for key in customer:
    print("Key only:", key)


# EXERCISE 5 - Lookup Table

print("\nEXERCISE 5")

tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15
}

tier = customer["tier"]
discount = tier_discounts.get(tier, 0)

original_price = 200
final_price = original_price * (1 - discount)

print("Tier:", tier)
print("Discount rate:", discount * 100, "%")
print("Final price: $", round(final_price, 2))


# EXERCISE 6 - List of Dictionaries

print("\nEXERCISE 6")

customers = [
    {"name": "Alice", "tier": "gold"},
    {"name": "Bob", "tier": "silver"},
    {"name": "Charlie", "tier": "bronze"}
]

for person in customers:
    discount = tier_discounts.get(person["tier"], 0)
    discount_amount = 300 * discount

    print(
        person["name"],
        "| Tier:", person["tier"],
        "| Discount amount: $", round(discount_amount, 2)
    )


# EXERCISE 7 - Nested Catalog

print("\nEXERCISE 7")

catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8}
}

for product, details in catalog.items():
    if details["stock"] < 20:
        print(product, "LOW STOCK")


# EXERCISE 8 - Sales by Region

print("\nEXERCISE 8")

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200}
]

totals = {}

for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]

    totals[region] = totals.get(region, 0) + amount

for region in sorted(totals):
    print(region, ":", totals[region])

print("\nAll 8 exercises completed!")
PY
