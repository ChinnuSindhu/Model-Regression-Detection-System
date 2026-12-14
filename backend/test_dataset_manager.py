
from dataset_manager import add_email

# Test 1: Duplicate ID
print("Test 1:", add_email(
    5,
    "I need another refund.",
    "Billing"
))

# Test 2: Invalid category
print("Test 2:", add_email(
    6,
    "My account is not working.",
    "Other"
))

# Test 3: Empty email
print("Test 3:", add_email(
    7,
    "",
    "Billing"
))

# Test 4: Valid email
print("Test 4:", add_email(
    6,
    "I have a question about your service.",
    "General Enquiry"
))

def update_email(email_id, new_email_text, new_category):

    dataset = load_dataset()

    valid_categories = [
        "Billing",
        "Technical Support",
        "Account Issues",
        "General Enquiry"
    ]

    if email_id not in dataset["email_id"].values:
        return "Error: Email ID not found!"

    if not new_email_text.strip():
        return "Error: Email text cannot be empty!"

    if new_category not in valid_categories:
        return "Error: Invalid category!"

    dataset.loc[
        dataset["email_id"] == email_id,
        "email_text"
    ] = new_email_text

    dataset.loc[
        dataset["email_id"] == email_id,
        "expected_category"
    ] = new_category

    dataset.to_csv(DATASET_PATH, index=False)

    return "Email updated successfully!"
