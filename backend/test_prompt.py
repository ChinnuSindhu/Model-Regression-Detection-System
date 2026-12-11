
from prompt_manager import load_prompt

prompt = load_prompt(2)

print("Prompt Version:", prompt["version"])
print("Prompt Name:", prompt["name"])
print("\nSystem Prompt:")
print(prompt["system_prompt"])
