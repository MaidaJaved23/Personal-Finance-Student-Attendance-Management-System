"""
Attendance Cleaner
------------------
Reads attendance.txt, cleans the names, finds the unique students with a set
and saves the sorted list to attendance_clean.csv.
Run with:  python attendance_cleaner.py
"""

import csv


def clean_names(lines):
    """Remove extra spaces, apply Title Case, skip blanks/header, and return sorted unique names."""
    cleaned_list = []
    for line in lines:
        name = " ".join(line.strip().split()).title()
        if name != "" and name.lower() != "name":
            cleaned_list.append(name)
    unique_students = set(cleaned_list)
    return sorted(unique_students)


def main(input_file="attendance.txt", output_file="attendance_clean.csv"):
    # 1. Read the file (one name per line)
    try:
        with open(input_file, encoding="utf-8-sig") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: {input_file} was not found. Put it in the same folder.")
        return
    except UnicodeDecodeError:
        print(f"Error: {input_file} must be saved as a UTF-8 text file.")
        return

    # 2. Clean, deduplicate, and sort names
    raw_count = sum(1 for line in lines if line.strip() != "" and line.strip().lower() != "name")
    print("Original number of records:", raw_count)

    if raw_count == 0:
        print("No names found. Nothing to clean.")
        return

    sorted_names = clean_names(lines)
    print("Unique students:", len(sorted_names))

    # 3. Save to attendance_clean.csv
    try:
        with open(output_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["name"])
            for name in sorted_names:
                writer.writerow([name])
    except PermissionError:
        print(f"Could not save. Close {output_file} if it is open elsewhere.")
        return

    # 4. Show the cleaned list
    print(f"\nCleaned attendance list (saved to {output_file}):")
    for name in sorted_names:
        print(" -", name)


if __name__ == "__main__":
    main()
