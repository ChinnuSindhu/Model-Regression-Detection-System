
import yaml
import os


PROMPT_FOLDER = os.path.join(os.path.dirname(__file__), "prompts")


def load_prompt(version):
    file_name = f"prompt_v{version}.yaml"
    file_path = os.path.join(PROMPT_FOLDER, file_name)

    with open(file_path, "r", encoding="utf-8") as file:
        prompt_data = yaml.safe_load(file)

    return prompt_data
