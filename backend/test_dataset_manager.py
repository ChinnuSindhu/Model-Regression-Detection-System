
from dataset_manager import add_email

# Test 1: Duplicate ID
print("Test 1:", add_email(
    5,
    "I need another refund.",
    "Billing"
))

# Test 2: Invalid category
print("Test 2:", add_email(
    8,
    "My account is not working.",
    "Other"
))

# Test 3: Empty email
print("Test 3:", add_email(
    9,
    "",
    "Billing"
))

# Test 4: Valid email
print("Test 4:", add_email(
    10,
    "I have a question about your service.",
    "General Enquiry"
))
