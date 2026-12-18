from classifier import classify_email

email = "I was charged twice for my subscription."

result = classify_email(email, 2)

print("Customer Email:", email)
print("Prompt Version: 2")
print("Predicted Category:", result)