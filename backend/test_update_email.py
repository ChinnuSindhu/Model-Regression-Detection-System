
from dataset_manager import update_email, load_dataset

result = update_email(
    1,
    "I want to request a refund for my order.",
    "Billing"
)

print(result)

dataset = load_dataset()

print("\nUpdated Email:")
print(dataset[dataset["email_id"] == 1])
