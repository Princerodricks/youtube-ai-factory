from core.ai_client import ask_ai
from core.prompt_manager import load_prompt


def run_prompt(prompt_file: str, **kwargs) -> str:

    prompt = load_prompt(prompt_file)

    for key, value in kwargs.items():

        prompt = prompt.replace(f"{{{key}}}", value)

    return ask_ai(prompt)