from agents.idea_agent import generate_idea
from agents.script_agent import generate_script

from core.output_manager import save_output


def main():

    # Generate Idea
    idea = generate_idea()
    save_output(
    idea,
    "idea",
    idea
    )

    # Generate Script
    script = generate_script(idea)
    save_output(
    idea,
    "script",
    script
    )

    print("\nGenerated Script:\n")
    print(script)


if __name__ == "__main__":
    main()