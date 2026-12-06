from pathlib import Path
import os
import shutil


def pick_destination_folder():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def publish_picture():
    beside_this_file = Path(__file__).resolve().parent
    source_picture = beside_this_file / "entry.png"
    target_picture = pick_destination_folder() / "entry.png"
    shutil.copyfile(source_picture, target_picture)


if __name__ == "__main__":
    publish_picture()
