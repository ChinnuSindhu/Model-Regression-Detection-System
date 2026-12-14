
import pandas as pd
import os

DATASET_PATH = os.path.join(
    os.path.dirname(__file__),
    "dataset",
    "golden_dataset.csv"
)


def load_dataset():
    return pd.read_csv(DATASET_PATH)



def add_email(email_id, email_text, expected_category):

    dataset = load_dataset()

    valid_categories = [
        "Billing",
        "Technical Support",
        "Account Issues",
        "General Enquiry"
    ]

    if email_id in dataset["email_id"].values:
        return "Error: Duplicate Email ID!"

    if not email_text.strip():
        return "Error: Email text cannot be empty!"

    if expected_category not in valid_categories:
        return "Error: Invalid category!"

    new_email = pd.DataFrame([{
        "email_id": email_id,
        "email_text": email_text,
        "expected_category": expected_category
    }])

    dataset = pd.concat(
        [dataset, new_email],
        ignore_index=True
    )

    dataset.to_csv(DATASET_PATH, index=False)

    return "Email added successfully!"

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

def delete_email(email_id):

    dataset = load_dataset()

    if email_id not in dataset["email_id"].values:
        return "Error: Email ID not found!"

    dataset = dataset[
        dataset["email_id"] != email_id
    ]

    dataset.to_csv(DATASET_PATH, index=False)

    return "Email deleted successfully!"

