import os, shutil

from textnode import (
    TextNode,
    TextType,
)


ROOT = os.path.dirname(os.path.dirname(__file__))
STATIC_FOLDER = os.path.join(ROOT, "static")
PUBLIC_FOLDER = os.path.join(ROOT, "public")


def recursive_copy(source_folder: str, destiny_folder) -> None:
    file_list = os.listdir(source_folder)

    for file in file_list:
        source_file_path = os.path.join(source_folder, file)
        destination_file_path = os.path.join(destiny_folder, file)

        if os.path.isfile(source_file_path):
            print(f"copying {source_file_path} to {destination_file_path}")
            shutil.copy(source_file_path, destination_file_path)
        else:
            if not os.path.exists(destination_file_path):
                os.mkdir(destination_file_path)
            recursive_copy(source_file_path, destination_file_path)


def copy_static_to_public() -> None:
    if not os.path.exists(STATIC_FOLDER):
        raise RuntimeError(f"static folder not found at: {ROOT}")

    if os.path.exists(PUBLIC_FOLDER):
        print("public already exists, deleting everything inside")
        shutil.rmtree(PUBLIC_FOLDER)
    os.mkdir(PUBLIC_FOLDER)

    recursive_copy(STATIC_FOLDER, PUBLIC_FOLDER)


def main() -> None:
    copy_static_to_public()


if __name__ == "__main__":
    main()
