from pathlib import Path
import json


CATEGORIES = {
    "Homework": ["hw", "homework", "assignment"],
    "Exam": ["exam", "midterm", "final"],
    "Quiz": ["quiz"],
    "Lecture": ["lecture", "slides", "ppt"],
    "Notes": ["note", "summary"],
    "Syllabus": ["syllabus"]
}


SOLUTION_KEYWORDS = [
    "solution",
    "answer",
    "soln"
]


def classify_file(filename):
    filename = filename.lower()

    for category, keywords in CATEGORIES.items():
        # Use any() to check whether a keyword matches
        if any(keyword in filename for keyword in keywords):
            return category

    # Return "Other" if nothing matched
    return "Other"


def is_solution(filename):
    filename = filename.lower()
    return any(keyword in filename for keyword in SOLUTION_KEYWORDS)


def get_file_info(filename):
    file = Path(filename)

    return {
        "name": file.name,
        "category": classify_file(file.name),
        "solution": is_solution(file.name),
        "extension": file.suffix.lower()
    }


if __name__ == "__main__":
    test_files = [
        "hw3.pdf",
        "exam2solution.pdf",
        "quiz1answers.pdf",
        "lecture01.pdf",
        "notes.txt"
    ]

    for file in test_files:
        print(json.dumps(get_file_info(file), indent=4))