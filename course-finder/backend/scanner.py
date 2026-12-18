from pathlib import Path
import re
import json

from classifier import get_file_info

COURSE_PATTERN = r"[A-Za-z]{2,4}[ -]?[0-9]{4}"
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def find_courses():
    downloads = Path.home() / "Downloads"
    courses = []

    if downloads.is_dir():
        for item in downloads.iterdir():
            if re.fullmatch(COURSE_PATTERN, item.name) and item.is_dir():
                if not item.is_symlink() and not item.is_junction():
                    courses.append(item.name)

    return sorted(courses)


def find_files(course):
    if course not in find_courses():
        return []

    course_path = Path.home() / "Downloads" / course
    files = []

    for item in course_path.iterdir():
        if item.is_file() and not item.is_symlink():
            if item.suffix.lower() in SUPPORTED_EXTENSIONS:
                files.append(get_file_info(item.name))

    return sorted(files, key=lambda file: file["name"])


if __name__ == "__main__":
    courses = find_courses()

    print(f"Found {len(courses)} courses")

    for course in courses:
        files = find_files(course)

        print(f"\n{course} - {len(files)} files")
        print(json.dumps(files, indent=4))
