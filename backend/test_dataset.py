
import pandas as pd

dataset = pd.read_csv("dataset/golden_dataset.csv")

print("Golden Dataset:")
print(dataset)

print("\nTotal Emails:", len(dataset))

print("\nCategory Count:")
print(dataset["expected_category"].value_counts())
# Dataset Validation

valid_categories = [
    "Billing",
    "Technical Support",
    "Account Issues",
    "General Enquiry"
]

# Check empty email text
if dataset["email_text"].isnull().any():
    print("Error: Empty email found!")
else:
    print("Email text validation: Passed")

# Check invalid categories
if not dataset["expected_category"].isin(valid_categories).all():
    print("Error: Invalid category found!")
else:
    print("Category validation: Passed")

# Check duplicate email IDs
if dataset["email_id"].duplicated().any():
    print("Error: Duplicate email ID found!")
else:
    print("Email ID validation: Passed")