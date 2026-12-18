# Find My Classes

A Python command-line scanner for course folders directly inside your home Downloads folder. It prints the name, category, solution flag, and extension for each file locally. It guesses categories and solutions from filename keywords. The website and API are planned.

## Run locally

Use Python 3.12 or later. No additional packages are required.

From the project root, run `python course-finder/backend/scanner.py`.

## Try it

Create a sample folder such as `Downloads/CSCI 4500` and put a few test files in it. The scanner lists PDF, DOCX, and TXT files directly inside each course folder, ignoring extension case.

Keep real documents outside this repository. Review terminal output before sharing screenshots because it contains local names.

## Supported Course Folder Formats

Course folders must contain a department code of 2–4
letters followed by a four-digit course number.

An optional space or hyphen is supported.

Examples:
- AI 4500
- AI-4500
- CSCI 2500
- MATH2010