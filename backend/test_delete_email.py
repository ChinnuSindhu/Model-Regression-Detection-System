
from dataset_manager import delete_email, load_dataset

result = delete_email(4)

print(result)

dataset = load_dataset()

print("\nUpdated Dataset:")
print(dataset)

print("\nTotal Emails:", len(dataset))
