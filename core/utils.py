import re


def make_filename(text: str) -> str:

    filename = text.lower()

    filename = re.sub(r"[^a-z0-9\s]", "", filename)

    filename = filename.replace(" ", "_")

    filename = "_".join(filename.split())

    return filename[:60]