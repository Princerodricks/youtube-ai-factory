from core.base_agent import run_prompt


def generate_script(idea: str) -> str:

    return run_prompt(
        "script.txt",
        idea=idea
    )