import os, shutil, sys

from textnode import (
    TextNode,
    TextType,
)
from markdown_blocks import (
    markdown_to_html_node,
    extract_title,
)


ROOT = os.path.dirname(os.path.dirname(__file__))
STATIC_FOLDER = os.path.join(ROOT, "static")
# # Original public folder, moved so we can publish on github pages
#PUBLIC_FOLDER = os.path.join(ROOT, "public")
PUBLIC_FOLDER = os.path.join(ROOT, "docs")
CONTENT_FOLDER = os.path.join(ROOT, "content")


def recursive_copy(source_folder: str, dest_path) -> None:
    file_list = os.listdir(source_folder)

    for file in file_list:
        source_file_path = os.path.join(source_folder, file)
        dest_file_path = os.path.join(dest_path, file)

        if os.path.isfile(source_file_path):
            print(f"copying {source_file_path} to {dest_file_path}")
            shutil.copy(source_file_path, dest_file_path)
        else:
            if not os.path.exists(dest_file_path):
                os.mkdir(dest_file_path)
            recursive_copy(source_file_path, dest_file_path)


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generationg page from {from_path} to {dest_path} using {template_path}")

    markdown = ""
    template = ""
    generated_page = ""

    with open(from_path, "r") as file:
        markdown = file.read()

    with open(template_path, "r") as file:
        template = file.read()
    
    html_string = markdown_to_html_node(markdown).to_html()

    title = extract_title(markdown)

    generated_page = template.replace("{{ Title }}", title)\
                             .replace("{{ Content }}", html_string)\
                             .replace('href="/', f'href="{basepath}')\
                             .replace('src="', f'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "x") as output:
        output.write(generated_page)


def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    filepath_list = os.listdir(dir_path_content)

    for filepath in filepath_list:
        source_file_path = os.path.join(dir_path_content, filepath)
        dest_file_path = os.path.join(dest_dir_path, filepath.replace(".md", ".html"))
        if os.path.isfile(source_file_path):
            generate_page(source_file_path, template_path, dest_file_path, basepath)
        else:
            generate_pages_recursive(source_file_path, template_path, dest_file_path, basepath)


def copy_static_to_public() -> None:
    if not os.path.exists(STATIC_FOLDER):
        raise RuntimeError(f"static folder not found at: {ROOT}")

    if os.path.exists(PUBLIC_FOLDER):
        print("public already exists, deleting everything inside")
        shutil.rmtree(PUBLIC_FOLDER)
    os.mkdir(PUBLIC_FOLDER)

    recursive_copy(STATIC_FOLDER, PUBLIC_FOLDER)


def main() -> None:
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_static_to_public()
    generate_pages_recursive(CONTENT_FOLDER, os.path.join(ROOT, "template.html"), PUBLIC_FOLDER, basepath)


if __name__ == "__main__":
    main()
