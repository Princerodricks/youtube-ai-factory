from pathlib import Path

from core.utils import make_filename


OUTPUT_DIR = Path("output")


def save_output(video_name: str, file_name: str, content: str) -> Path:

    video_folder = OUTPUT_DIR / make_filename(video_name)

    video_folder.mkdir(parents=True, exist_ok=True)

    file_path = video_folder / f"{file_name}.txt"

    file_path.write_text(content, encoding="utf-8")

    return file_path