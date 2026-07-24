from core.ai_client import ask_ai
from core.prompt_manager import load_prompt


def generate_idea() -> str:

    prompt = load_prompt("idea.txt")

    return ask_ai(prompt)