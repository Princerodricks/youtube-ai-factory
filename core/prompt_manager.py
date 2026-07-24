from pathlib import Path


PROMPTS_DIR = Path("prompts")


def load_prompt(filename: str) -> str:

    prompt_file = PROMPTS_DIR / filename

    return prompt_file.read_text(encoding="utf-8")